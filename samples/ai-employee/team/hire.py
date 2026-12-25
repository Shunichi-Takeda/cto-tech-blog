"""ひな形から AI 社員を 1 人迎える。使い方: python3 hire.py <ID> <名前> <役割> <上長>"""
import pathlib, re, sys

emp_id, name, role, manager = sys.argv[1:]
if not re.fullmatch(r"[a-z][a-z0-9-]*", emp_id):
    sys.exit("ID は英小文字・数字・ハイフンで付けてください")

home = pathlib.Path("employees") / emp_id
home.mkdir(parents=True)  # 同じ ID がいれば、ここで止まる
for d in ("inbox", "work", "outbox", "memory", "cannot", "requests"):
    (home / d).mkdir()
(pathlib.Path("state") / emp_id).mkdir(parents=True, exist_ok=True)  # AI には触らせない記録
text = pathlib.Path("template/profile.md").read_text(encoding="utf-8")
(home / "profile.md").write_text(text.format(name=name, role=role, manager=manager), encoding="utf-8")
(home / "memory/handover.md").write_text("（まだ勤務していない）\n", encoding="utf-8")
(home / "memory/howto.md").write_text("（まだ無い）\n", encoding="utf-8")
print(f"{name} を迎えました: {home}")
