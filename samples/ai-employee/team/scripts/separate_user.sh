#!/bin/bash
# AI だけを別の利用者に分ける（Linux 用。1回だけ、管理者で動かす）
# 使い方: sudo scripts/separate_user.sh <AIの利用者名> <人の利用者名> <窓口のフォルダ>
set -euo pipefail
ai="$1"; human="$2"; launcher="$(cd "$3" && pwd)"; cd "$(dirname "$0")/.."
id "$ai" >/dev/null 2>&1 || useradd --create-home --shell /usr/sbin/nologin "$ai"
chown -R "$human": . "$launcher"; chmod -R go-w .                    # 決まり・関所・依頼は、AI には読むだけ
chmod 700 "$launcher"; mkdir -p state; chattr -a state/denied.log 2>/dev/null || true; touch state/denied.log         # 鍵のある窓口は、見えもしない
chown "$human": state/denied.log; chmod 711 state; chmod 622 state/denied.log   # 止めた記録だけは書ける。読めない
chattr +a state/denied.log 2>/dev/null || echo "止めた記録を、追記だけの形にできませんでした。AI が空にできます" >&2   # 消す・空にするを止める。嘘の行を足すことは防げない
find state -mindepth 1 -maxdepth 1 -type d -exec chmod 700 {} +
for me in employees/*/; do
  for d in work outbox memory cannot requests; do                     # AI が書けるのは、ここだけ
    chown -R "$ai:$(id -gn "$human")" "$me$d"; chmod -R g+rwX "$me$d"; chmod g+s "$me$d"
  done
done
echo "分けました。AI_USER=$ai を付けて scripts/shift.sh を動かしてください"
