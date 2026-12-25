"""うっかりを止める。どのフォルダで起動しても効くように、~/.claude/ に置く"""
import json, re, sys

RULES = [  # 止めるもの, 理由
    (r"(?<![\w)!\\])\.env(?!\w|\.example|\.sample)", ".env には鍵があります。要る値の名前だけを、人に聞いてください"),
    (r"\bgit\b(?!\s+stash)[^\n]*\bpush\b", "push は人がします。変更の説明を書いて、終わってください"),
]
try:
    call = json.load(sys.stdin)
    args = call["tool_input"]
    text = "\n".join(str(args.get(k, "")) for k in ("command", "file_path", "path", "pattern", "glob"))
    for rule, why in RULES:
        if re.search(rule, text):
            print(why, file=sys.stderr)
            sys.exit(2)      # 終わり方で止める。画面に出した文字には左右されない
except Exception as e:
    print(f"判定できないので止めました: {type(e).__name__}", file=sys.stderr)
    sys.exit(2)
