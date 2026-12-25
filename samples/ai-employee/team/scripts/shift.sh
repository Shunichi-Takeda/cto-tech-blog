#!/bin/bash
# 1人分の勤務。使い方: scripts/shift.sh <ID>
# AI_USER=<名前> を付けると、AI だけを別の利用者で動かす（scripts/separate_user.sh を参照）
# 人が見るべきことが1つでもあれば、0 以外で終わる
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
export EMPLOYEE_ID="${1:?IDを付けてください}"
me="employees/$EMPLOYEE_ID"; st="state/$EMPLOYEE_ID"   # state/ は、AI が読み書きできない場所
[ -f "$me/profile.md" ] || { echo "$EMPLOYEE_ID はいません" >&2; exit 1; }
[ -e STOP ] && { echo "全員停止中です"; exit 0; }   # touch STOP で全員を止める
limit=$(command -v timeout || command -v gtimeout) || { echo "timeout が無いので始めません" >&2; exit 1; }
mkdir -p "$st/given"; chmod 700 "$st"; rc=0
look() { echo "$EMPLOYEE_ID: $* 人が見てください" >&2; rc=1; }

# 勤務は50分で打ち切る。60分より古い錠は、電源が落ちたときの残りなので外す
find "$st/lock" -maxdepth 0 -mmin +60 -exec rmdir {} \; 2>/dev/null
mkdir "$st/lock" 2>/dev/null || { echo "$EMPLOYEE_ID: 前の勤務が続いています" >&2; exit 1; }
trap 'rmdir "$st/lock"' EXIT

# 通信の制限は再起動で消える。消えたままなら、AI を起こさない
[ -z "${AI_USER:-}" ] || python3 scripts/check_network.py "$AI_USER" || exit 1

# 渡した回数は、AI が書けない state/ に付ける。渡すのは、新しい依頼と「作業中」の続きだけ
files=""
for f in "$me"/inbox/*.md; do
  [ -f "$f" ] || continue
  n="${f##*/}"; w="$me/work/$n"; g="$st/given/$n"; c=$(cat "$g" 2>/dev/null || echo 0)
  if [ "$c" -eq 0 ]; then
    if [ -e "$w" ]; then mv "$w" "$st/early-$n"; look "$n: 渡す前から記録がありました（$st/early-$n へ移した）。"; fi
  elif [ ! -f "$w" ] || grep -q '^status: 作業中' "$w"; then
    if [ "$c" -ge 3 ]; then look "$n: 3回渡しても終わりません。"; continue; fi
  elif grep -qE '^status: (確認待ち|人の作業待ち|完了)' "$w"; then continue
  else look "$n: status が読めません。"; continue; fi
  echo $((c + 1)) > "$g"; files+=" $f"
done

if [ -n "$files" ]; then
  run=("$limit" -k 1m 50m claude -p "$me として勤務を始めてください。無人で動いています。依頼:$files" --permission-mode acceptEdits)
  [ -n "${AI_USER:-}" ] && run=(sudo -u "$AI_USER" -H env "EMPLOYEE_ID=$EMPLOYEE_ID" "PATH=$PATH" "${run[@]}")
  "${run[@]}" || look "勤務が途中で止まりました（$?）。"
else
  echo "$EMPLOYEE_ID: AI に渡す依頼がありません"
fi

# 途中で止まっても、そこまでの記録は残す。ほかの人の記録と重なったら、少し待ってやり直す
saved=1
for _ in 1 2 3 4 5; do
  git add "$me" && { git diff --cached --quiet -- "$me" || git commit -qm "勤務 $EMPLOYEE_ID $(date '+%F %H:%M')" -- "$me"; } && { saved=0; break; }
  sleep 2
done
[ $saved -eq 0 ] || look "記録を残せませんでした。"
exit $rc
