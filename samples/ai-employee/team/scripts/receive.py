"""チャットの投稿（JSON）を受け取る。上長かどうかは、本文ではなく送信者の ID で決める
使い方: MANAGER_ID=U_TANAKA python3 scripts/receive.py hajime < posts.json
上長の投稿は inbox/ へ。ほかの人の投稿は、AI が読めない state/ へ置き、人が見る"""
import json, os, pathlib, sys

MANAGER_ID = os.environ["MANAGER_ID"]  # AI が書き換えられない所で渡す
TEAM = pathlib.Path(__file__).resolve().parent.parent
INBOX, HELD = TEAM / "employees" / sys.argv[1] / "inbox", TEAM / "state" / sys.argv[1] / "held"
HELD.mkdir(parents=True, exist_ok=True)

for post in json.load(sys.stdin):
    is_manager = post["user_id"] == MANAGER_ID
    body = "\n".join("> " + line for line in post["text"].splitlines())
    path = (INBOX if is_manager else HELD) / f"{int(post['id']):05d}.md"
    if path.exists():  # 同じ投稿を2回受け取らない
        continue
    path.write_text(f"from_manager: {str(is_manager).lower()}\n\n{body}\n", encoding="utf-8")
    if not is_manager:
        print(f"上長ではない人の投稿です。人が見てください: {path}", file=sys.stderr)
