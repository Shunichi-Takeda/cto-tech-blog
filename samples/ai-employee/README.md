# AI社員の職場の見本

Zenn の連載「AI社員の雇い方」（全7回）の見本です。第1回から第6回で足したものを、1つに重ねてあります。
連載のために作ったもので、弊社で使っている仕組みそのものではありません。

> **漏れても、消えても困らない資料だけで試してください。** AIと人が同じログイン名のままでは、ここにある決まりや歯止めは、うっかりを減らすだけです。AIを専用のログイン名に分けた形では、本物のAIをまだ通していません。

まだ1人も雇っていない人は、第1回の貼る文から始めるほうが簡単です。ここは、2人目を迎える人、無人で動かしたい人に向けたものです。

## 入っているもの

| 場所 | 中身 | 連載 |
|---|---|---|
| `team/` | AI社員の職場。決まり、2人以上を迎える形、受け取り口、勤務を始めるスクリプト | 1〜4・6・7 |
| `launcher/` | 承認の窓口。AIの申請を人が見て、承認した中身だけを実行する | 5 |
| `claude-user/` | 自分のパソコン用の、小さな歯止め | 4 |
| `worth_it.py` | 任せると得かを計算する | 7 |
| `STOP.md` | 止まったとき・止めたいときの表 | 7 |
| `results/` | 試験の条件と結果。`through.md` は、始めから通した試験 | 全部 |

## 要るもの

- Mac か Linux、Git、Python 3.9 以上
- Claude Code 2.1.295 以上（古い版では、歯止めが落ちたときに素通りすることがあります）
- Mac は `brew install coreutils`（勤務を時間で打ち切る `timeout` のため）

## 1. AIを動かさずに、歯止めを確かめる

`team/` は、このリポジトリの外へ写して使います。

```bash
git clone https://github.com/Shunichi-Takeda/cto-tech-blog.git
cd cto-tech-blog/samples/ai-employee
cp -R team ~/ai-team && cd ~/ai-team && git init
python3 tests/check_guard.py
```

14通りの操作に「OK」が並び、「全部、思ったとおりです」と出れば成功です。

## 2. 1人迎えて、働いてもらう

```bash
python3 hire.py hajime はじめ 会議メモの清書 tanaka
git add -A && git commit -m "はじめを迎える"

MANAGER_ID=U_TANAKA python3 scripts/receive.py hajime <<'EOF'
[{"id":101,"user_id":"U_TANAKA","text":"次のメモを清書してください。\n棚卸しは1/20。担当表は高橋さん"}]
EOF

scripts/shift.sh hajime
```

`shift.sh` は、ここで初めてAIを動かします（利用料がかかります）。終わったら `employees/hajime/` を開きます。成果は `outbox/`、進み具合は `work/00101.md` にあります。成果の代わりに質問が書かれていることもあります。

質問に答えるときは、同じ番号を付けて、もう1度頼みます。

```bash
MANAGER_ID=U_TANAKA python3 scripts/receive.py hajime <<'EOF'
[{"id":102,"user_id":"U_TANAKA","text":"#101 宛先は倉庫の担当者です"}]
EOF
scripts/shift.sh hajime
```

2人目も `hire.py` で迎えます。決まりは全員で1つ、名前・上長・ノートは1人ずつです。

## 3. 承認の窓口を試す（AIは要りません）

AIの代わりに、申請を手で置いてみます。窓口も、AIの手が届かない場所へ写します。

```bash
# cto-tech-blog/samples/ai-employee で
cp -R launcher ~/ai-launcher
E=~/ai-team/employees/hajime
echo 'お知らせの本文' > $E/outbox/news.md
echo '{"job":"publish","to":"取引先","file":"outbox/news.md"}' > $E/requests/101.json

python3 ~/ai-launcher/run_requests.py $E      # 承認待ちになり、番号が出る
touch ~/ai-launcher/approved/<出た番号>        # 中身を読んでから、承認する
PUBLISH_KEY=dummy python3 ~/ai-launcher/run_requests.py $E
```

承認のあとで `news.md` を1文字でも変えると、公開されずに承認待ちへ戻ります。「公開」は文字を表示するだけの代わりのもので、外には出ません。

## 4. AIを専用のログイン名に分ける（Linux だけ）

`team/scripts/separate_user.sh` と `limit_network.sh` を、管理者で動かします。パソコンの利用者と通信の設定を変えるので、先に中身と [results/ep5.md](results/ep5.md) を読んでください。`team/tests/check_boundary.sh` で、止まるはずの操作が止まるかを確かめられます。

## 確かめたことと、まだのこと

- 確かめた: 2人を同時に1回ずつ動かし、清書・質問・公開の申請まで進んだ。上長ではない人の投稿は、AIに渡らなかった（Claude Code 2.1.358、Claude Opus 5.6、AIと人は同じログイン名）
- 確かめた: ログイン名を分けると、決まりの書き換え・鍵の読み取り・自分での承認が止まる（AIの代わりに、コマンドを直接打った）
- まだ: 分けたログイン名で、本物のAIを最後まで通すこと
- 入っていない: チャットから投稿を取ってくる所、質問をチャットへ返す所、止まったことを人に知らせる所

登場する名前・資料・数字は、どれも架空です。

## ライセンス

[MIT License](LICENSE)
