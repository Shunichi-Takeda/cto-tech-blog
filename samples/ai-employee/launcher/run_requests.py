"""AI の申請を読み、決めた仕事だけを実行する。鍵はこちらにだけ置く"""
import datetime, difflib, fcntl, hashlib, json, os, pathlib, sys, time

AI = pathlib.Path(sys.argv[1]).resolve()          # AI 社員のフォルダ
HERE = pathlib.Path(__file__).resolve().parent     # AI からは書けない場所
PENDING, APPROVED = HERE / "pending", HERE / "approved"
LIMIT = 24 * 3600                                  # 承認は1日で切れる
for d in (PENDING, APPROVED):
    d.mkdir(exist_ok=True)
lock = open(HERE / "lock", "w")
fcntl.flock(lock, fcntl.LOCK_EX)                   # 2つ同時に動かさない（二重の公開を防ぐ）

def preview(to, files):
    print(f"  下書きを表示環境に出しました（{len(files)}ファイル）")

def publish(to, files):              # files は (名前, 中身) の並び。照合したものと同じ中身が渡る
    key = os.environ["PUBLISH_KEY"]  # AI のいる環境には無い
    print(f"  公開しました（宛先 {to}・{len(files)}ファイル・鍵の長さ {len(key)}）")

# 仕事の名前: (実行するもの, 人の承認が要るか)
JOBS = {"preview": (preview, False), "publish": (publish, True)}

def show(data):
    """人に見せる形。見えない文字は <番号> に、文字でない添付は中身の番号にする"""
    try:
        return "".join(c if c.isprintable() or c in "\n\t　" else f"<{ord(c):x}>" for c in data.decode("utf-8"))
    except UnicodeDecodeError:
        return f"（文字ではない添付。{hashlib.sha256(data).hexdigest()}。元のファイルを開いて確かめる）"

def changes(old, new):
    a, b = old.split("\n"), new.split("\n")
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            yield from ("  前: " + x for x in a[i1:i2])
            yield from ("  後: " + x for x in b[j1:j2])

def log(*words):
    with open(HERE / "done.log", "a", encoding="utf-8") as f:
        print(f"{datetime.datetime.now():%F %H:%M}", *words, file=f)

# 1. 申請を全部読み、中身から番号を計算する
todo = []
for path in sorted((AI / "requests").glob("*.json")):
    try:
        req = json.loads(path.read_text(encoding="utf-8"))
        job, to, files = req["job"], req["to"], []
        JOBS[job]
        for name in [req["file"], *req.get("with", [])]:
            file = (AI / name).resolve()
            if not file.is_relative_to(AI / "outbox"):
                raise ValueError("outbox の外のファイルです")
            files.append((name, file.read_bytes()))
    except Exception as e:
        print(f"{path.name}: 断りました（{type(e).__name__}: {e}）")
        continue
    line = lambda s: show(str(s).encode()).replace("\n", "<改行>")  # 宛先と名前は、1行に収める
    text = f"仕事: {line(job)}\n宛先: {line(to)}\nファイル: {len(files)}つ"
    for n, d in files:               # 中身の行には、必ず | を付ける。本文に、添付のふりをした行を書かれても見分けられる
        text += f"\n## {line(n)}\n| " + show(d).replace("\n", "\n| ")
    # 番号には、仕事・宛先・本文・添付の全部を入れる。1つでも変われば、別の番号になる
    items = [job, to, [[n, hashlib.sha256(d).hexdigest()] for n, d in files]]
    todo.append((path, job, to, files, text, hashlib.sha256(json.dumps(items).encode()).hexdigest()))

# 2. いま出ている申請のどれとも合わない承認と、1日より前の承認は消す
now = {t[-1] for t in todo}
for ok in APPROVED.iterdir():
    if ok.name not in now or time.time() - ok.stat().st_mtime > LIMIT:
        (PENDING / (ok.name + ".old")).touch()
        ok.unlink()

# 3. 承認の要らない仕事と、承認のある仕事だけを実行する
for path, job, to, files, text, digest in todo:
    run, needs_approval = JOBS[job]
    ok, last = APPROVED / digest, PENDING / (path.name + ".last")
    if needs_approval and not ok.exists():
        before = last.read_text() if last.exists() else digest
        if before != digest and (PENDING / (before + ".old")).exists():
            print(f"{path.name}: 承認した版から変わりました。前の承認は消しました")
            print("\n".join(changes((PENDING / before).read_text(encoding="utf-8"), text)))
        last.write_text(digest)
        (PENDING / digest).write_text(text, encoding="utf-8")  # 人が見る写し
        print(f"{path.name}: 承認待ち。pending/{digest} を全部読み、よければ touch approved/{digest}")
        continue
    who = f"{ok.owner()} {datetime.datetime.fromtimestamp(ok.stat().st_mtime):%F %H:%M}" if ok.exists() else "要らない仕事"
    print(f"{path.name}: 実行します（承認: {who}）")
    log("始める", path.name, digest, "承認:", who)
    ok.unlink(missing_ok=True)       # 承認は1回で使い切る
    try:
        run(to, files)
        path.unlink()
        log("済み", path.name, digest)
    except Exception as e:           # 失敗しても次の申請へ進む。出し直すには、もう1度承認が要る
        log("失敗", path.name, digest, type(e).__name__)
        print(f"  失敗しました（{type(e).__name__}）。外に出たかどうかは、人が確かめてください")
