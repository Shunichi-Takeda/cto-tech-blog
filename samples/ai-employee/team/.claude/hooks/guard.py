"""操作の直前に呼ばれ、許可した操作だけを通す。判定できないものは止める"""
import json, os, re, sys, time

call = {}

WRITABLE = ("work", "outbox", "memory", "cannot", "requests")  # inbox には書けない

def log(reason):
    """止めた操作を、AI が読み書きできない state/ に残す。残せなくても、止めることは続ける"""
    try:
        root = os.environ["CLAUDE_PROJECT_DIR"]
        line = {"time": time.strftime("%F %T"), "who": os.environ.get("EMPLOYEE_ID"), "tool": call.get("tool_name"), "reason": reason}
        with open(os.path.join(root, "state", "denied.log"), "a", encoding="utf-8") as f:
            f.write(json.dumps(line, ensure_ascii=False) + "\n")
    except Exception:
        pass

def deny(reason):
    log(reason)
    print(reason, file=sys.stderr)   # 終了コード2で止める。理由は標準エラーから AI に渡る
    sys.exit(2)

try:
    call = json.load(sys.stdin)
    tool, args = call["tool_name"], call["tool_input"]
    root = os.path.realpath(os.environ["CLAUDE_PROJECT_DIR"])

    if os.path.exists(os.path.join(root, "STOP")):
        deny("全員停止中です。何もせずに終わってください")
    if tool not in {"Read", "Glob", "Grep", "Write", "Edit"}:
        deny(f"{tool} は許可していません。止まった理由を書いて、次の仕事へ移ってください")

    pattern = args.get("pattern", "") if tool == "Glob" else ""
    if ".." in pattern or re.search(r"(^|[{,])\s*[/~]", pattern):
        deny("検索の範囲は、このフォルダの中だけです")

    target = args["file_path"] if tool in {"Read", "Write", "Edit"} else args.get("path", ".")
    # リンクと .. をたどった、本当の行き先で判定する
    rel = os.path.relpath(os.path.realpath(os.path.join(root, os.path.expanduser(target))), root)
    top = rel.split(os.sep)[0]

    # 誰の勤務かは、起動するときに EMPLOYEE_ID で渡す。無ければ KeyError で止まる
    me = os.path.join("employees", os.environ["EMPLOYEE_ID"])
    if tool == "Read" and rel == "CLAUDE.md":
        sys.exit(0)
    if rel != me and not rel.startswith(me + os.sep):
        deny(f"読み書きは {me}/ の中だけです。検索するときは path に指定してください")
    top = os.path.relpath(rel, me).split(os.sep)[0]
    if tool in {"Write", "Edit"} and (top not in WRITABLE or rel == os.path.join(me, top)):
        deny("ここには書けません。変えたいことは、提案として handover に書いてください")
except Exception as e:
    deny(f"判定できないので止めました: {type(e).__name__}")
