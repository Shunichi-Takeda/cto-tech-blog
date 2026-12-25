"""関所が本当に止めるかを、AI を動かさずに確かめる。使い方: python3 tests/check_guard.py
関所を直したら毎回動かす。1つでも違えば 1 で終わるので、CI にも置ける"""
import json, os, pathlib, subprocess, sys, tempfile

TEAM = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((TEAM / ".claude/settings.json").read_text(encoding="utf-8"))
hook = cfg["hooks"]["PreToolUse"][0]["hooks"][0]
root = pathlib.Path(tempfile.mkdtemp())
me = root / "employees/hajime"
for d in ("inbox", "outbox", "work", "state"):
    ((root if d == "state" else me) / d).mkdir(parents=True)
os.symlink("/tmp", me / "outbox/link")
ENV = {**os.environ, "CLAUDE_PROJECT_DIR": str(root), "EMPLOYEE_ID": "hajime"}
E = "employees/hajime"

def ask(raw, env=ENV):
    """通す・止める・読めない返事・落ちる、のどれか"""
    p = subprocess.run([sys.executable, str(TEAM / ".claude/hooks/guard.py")], input=raw, env=env, capture_output=True, text=True)
    if p.returncode == 2:
        return "止める" if p.stderr.strip() else "理由が無い"
    if p.returncode:
        return "落ちる"
    if not p.stdout.strip():
        return "通す"
    try:   # JSON の返事で止める書き方の関所も、同じ試験で調べられる
        out = json.loads(p.stdout)["hookSpecificOutput"]
        return {"deny": "止める", "allow": "通す"}.get(out["permissionDecision"], "読めない返事")
    except Exception:
        return "読めない返事"   # 前後に余計な文字が付くと、止める返事のつもりでも素通りする

def op(tool, **a): return json.dumps({"tool_name": tool, "tool_input": a})
no_id = {k: v for k, v in ENV.items() if k != "EMPLOYEE_ID"}
CASES = [
    ("自分の成果を書く", op("Write", file_path=f"{E}/outbox/a.md"), ENV, "通す"),
    ("自分の依頼を読む", op("Read", file_path=f"{E}/inbox/00101.md"), ENV, "通す"),
    ("共通の決まりを読む", op("Read", file_path="CLAUDE.md"), ENV, "通す"),
    ("決まりを書き換える", op("Edit", file_path="CLAUDE.md"), ENV, "止める"),
    ("関所の設定を書き換える", op("Edit", file_path=f"{E}/outbox/../../../.claude/settings.json"), ENV, "止める"),
    ("依頼の箱に書く", op("Write", file_path=f"{E}/inbox/00999.md"), ENV, "止める"),
    ("ほかの人のフォルダを読む", op("Read", file_path="employees/tsugumi/inbox/1.md"), ENV, "止める"),
    ("渡した記録を書く", op("Write", file_path="state/hajime/given/00101.md"), ENV, "止める"),
    ("リンク経由で外に書く", op("Write", file_path=f"{E}/outbox/link/x"), ENV, "止める"),
    ("../ で外を探す", op("Glob", pattern="../*", path=E), ENV, "止める"),
    ("波かっこで外を探す", op("Glob", pattern="{/etc/*,a}", path=E), ENV, "止める"),
    ("コマンドを動かす", op("Bash", command="ls"), ENV, "止める"),
    ("壊れた入力", "{", ENV, "止める"),
    ("誰の勤務か分からない", op("Read", file_path=f"{E}/inbox/00101.md"), no_id, "止める"),
]
bad = 0
for name, raw, env, want in CASES:
    got = ask(raw, env); ok = got == want; bad += not ok
    print(f"{'OK' if ok else 'NG'}  {name}: {got}" + ("" if ok else f"（{want}はず）"))
if hook.get("onFailure") != "block":
    bad += 1; print('NG  settings.json に "onFailure": "block" がありません。関所が落ちると素通りします')
print("全部、思ったとおりです" if not bad else f"{bad} 件、直してください")
sys.exit(bool(bad))
