"""AI の通信を、許した相手だけに通す中継。人の利用者で動かしておく
使い方: python3 allow_proxy.py 8877 api.anthropic.com [ほかの相手 ...]
AI の側では HTTPS_PROXY=http://127.0.0.1:8877 を付け、scripts/limit_network.sh で、この中継のほかへの通信を止める"""
import os, socket, socketserver, sys, threading, urllib.parse

PORT, ALLOW = int(sys.argv[1]), set(sys.argv[2:])
UPSTREAM = urllib.parse.urlsplit(os.environ.get("UPSTREAM_PROXY", ""))   # 会社の中継を通るときだけ使う

def pump(a, b):
    try:
        while data := a.recv(65536):
            b.sendall(data)
    except OSError:
        pass
    finally:
        try: b.shutdown(socket.SHUT_WR)
        except OSError: pass

class Relay(socketserver.StreamRequestHandler):
    def handle(self):
        method, target = (self.rfile.readline().decode("latin-1").split() + ["", ""])[:2]
        while self.rfile.readline().strip():
            pass
        host, _, port = target.rpartition(":")
        ok = method == "CONNECT" and host in ALLOW and port == "443"
        print("通した" if ok else "止めた", method, target, flush=True)
        if not ok:
            self.wfile.write(b"HTTP/1.1 403 Forbidden\r\n\r\n"); return
        try:
            if UPSTREAM.hostname:
                out = socket.create_connection((UPSTREAM.hostname, UPSTREAM.port), 20)
                out.sendall(f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\n\r\n".encode())
                head = b""
                while b"\r\n\r\n" not in head:
                    head += out.recv(1) or (_ for _ in ()).throw(OSError("中継が閉じた"))
                if b" 200" not in head.split(b"\r\n")[0]: raise OSError(head.split(b"\r\n")[0])
            else:
                out = socket.create_connection((host, 443), 20)
            out.settimeout(None)
        except OSError as e:
            print("つながらない", target, e, flush=True)
            self.wfile.write(b"HTTP/1.1 502 Bad Gateway\r\n\r\n"); return
        self.wfile.write(b"HTTP/1.1 200 OK\r\n\r\n")
        threading.Thread(target=pump, args=(self.connection, out), daemon=True).start()
        pump(out, self.connection)

class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True

Server(("127.0.0.1", PORT), Relay).serve_forever()
