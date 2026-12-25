"""AI の利用者の通信が絞られているかを、勤務の前に確かめる。使い方: check_network.py <AIの利用者名>
手元に空きの受け口を開け、AI の利用者からつなぐ。中継ではない相手につながったら、制限が消えている（再起動のあとなど）"""
import socket, subprocess, sys
s = socket.create_server(("127.0.0.1", 0))
code = f"import socket;socket.create_connection(('127.0.0.1',{s.getsockname()[1]}),3)\nprint('open')"
p = subprocess.run(["sudo", "-u", sys.argv[1], "python3", "-c", code], cwd="/", capture_output=True, text=True, timeout=20)
if "open" in p.stdout:
    sys.exit("通信の制限が入っていません。scripts/limit_network.sh on を先に動かしてください")
if "ConnectionRefusedError" not in p.stderr:   # つながらなかった、と言い切れないときも始めない
    sys.exit("通信の制限を確かめられません: " + p.stderr.strip()[-200:])
