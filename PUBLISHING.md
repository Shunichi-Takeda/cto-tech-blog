# PUBLISHING.md — Zenn 公開フロー

本リポジトリの草案を **Zenn Publication [`stock_inc`](https://zenn.dev/p/stock_inc)** に公開するための手順書。
マーケティング広報チームとすり合わせた運用体制（草案 → Zenn形式に変換 → `published: false` で PR → 体裁・校正レビュー → 承認後 `published: true` で merge → 公開）をそのまま実行できる形にしたもの。

> ⚠️ **本リポジトリは public である。** `articles/drafts/` に草案を置いた時点で、
> Draft PR であっても誰でも読める。**ここに置いてよいのは「公開すると決めたもの」だけ**である。
> 書くと決めていないネタ・公開留保がかかったもの・取り下げたものは、リポジトリ外（Stock ノート等）で別管理する（AGENTS.md §2）。

---

## 1. ディレクトリの役割（リポジトリ分離後）

```
articles/
├── <slug>.md        ← ★ Zenn が読むのはここだけ。公開/下書き中の記事の正本
├── drafts/          ← 執筆中の草案（Zenn からは完全に無視される）
└── published/       ← 公開済みの索引（INDEX.md）。記事ファイルは移動しない
images/              ← 記事に貼る画像（Zenn の画像置き場）
```

Zenn の GitHub 連携は **`articles/` 直下の `*.md` だけ**を記事として扱う。サブディレクトリは走査されないため、`drafts/` を同じリポジトリに置いても Zenn には出ない（ただし GitHub 上では公開されている）。

判定オントロジー（公開可否の判定基準と文体判定）は非公開の別リポジトリにある。判定基準そのものが自社の弱点の所在を示すためである。

> ⚠️ **公開後に `articles/<slug>.md` を移動・削除しない。**
> ファイルを消しても Zenn 側の記事は消えず（削除はダッシュボードからのみ）、逆にファイルが残っていると復活しうる。
> したがって従来の「公開したら `published/` に移す」運用は成立しない。**公開済み記事も `articles/` 直下に残し、`articles/published/INDEX.md` に公開URLを追記する**方式に変えている。

## 2. Zenn 側の状態（2026-08-26 時点）

[デプロイ設定](https://zenn.dev/dashboard/deploys) で確認済みの内容。

| 項目 | 状態 |
|---|---|
| 連携アカウント | Zenn アカウント「株式会社Stock」（Publication **Stock Tech Blog** = `stock_inc` に所属） |
| 連携リポジトリ | `Shunichi-Takeda/cto-tech-blog`（本リポジトリ） |
| デプロイ対象ブランチ | `main` — main への merge が公開トリガー |
| PRで下書きデプロイ | **有効**（PRのブランチが下書きとしてデプロイされる。§2.1） |
| プラン | 無料（PRバナー等の Pro 機能は使えない） |

Publication への紐付けは frontmatter の `publication_name: "stock_inc"`（Zenn のダッシュボードが指定する値そのもの）。これが無いと個人アカウントの記事として公開されてしまうため、`scripts/validate_zenn.py` で必須チェックにしている。

過去のデプロイは「デプロイ成功 / 更新されたファイルはありません」で記録されている。`articles/` 直下に記事が無かったため（= `drafts/` は走査されない）で、想定通りの挙動である。

### 2.1 レビューの分担

体裁・校正レビューは **Zenn のレビュー機能**で行う。マーケティング広報チームが Zenn の実画面で確認できるため忠実度が最も高い。

| 役割 | 場所 | 見るもの |
|---|---|---|
| **体裁・校正レビュー** | **Zenn のレビューページ**（`https://zenn.dev/articles/<slug>/review`） | 実際の表示・文章の体裁 |
| 技術・公開ガードのレビュー | GitHub PR | 変換の正しさ、機密情報ガード、CI結果 |

**「PRで下書きデプロイ」が有効なので、merge しなくても PR のブランチが下書きとしてデプロイされる。** レビューのために main へ merge する必要はない（実測確認済み: ブランチ `article/<slug>` のデプロイで下書きが生成された）。

レビュアーは記事ごとに設定する（編集画面右サイドバー → 「レビュアーを追加する」）。**レビュアー設定は GitHub からのデプロイでは消えない。**
レビューページは行番号付きのソースが並び、**行または選択範囲にコメント**を付けられる（GitHub のレビューに近い操作）。「AIレビューを実行」ボタンもある。

> ⚠️ **無料プランではレビューコメントは1記事あたり3件まで。** 校正の指摘が多い記事では足りない。
> 運用としては「**3件に収まらない場合は1コメントにまとめる**」か、指摘だけ GitHub PR のコメントに出す。恒常的に足りなければ Pro プランを検討する。

> PR を merge せずに閉じても、デプロイ済みの下書きは Zenn 側に残る（コンテンツの削除はダッシュボードからのみ）。取り下げる場合はダッシュボードで削除する。

補助手段として GitHub PR の rich diff（Files changed → 「Display the rich diff」）も使えるが、Zenn 独自記法（`:::message` / `:::details` / `@[...]` / 数式 / mermaid）は描画されない。`scripts/validate_zenn.py` がそれらの使用を警告する。

## 3. 記事1本の流れ

### Step 1. 草案を書く

`articles/drafts/YYYY-MM-DD_slug.md` に、これまでの frontmatter 形式のまま書く。Zenn を意識する必要はない。

### Step 2. Zenn 形式に変換

```bash
python3 scripts/draft_to_zenn.py articles/drafts/2026-08-06_ecs-task-definition-rollback-illusion.md
```

このスクリプトが機械的に済ませること:

| 変換 | 内容 |
|---|---|
| frontmatter | `title` / `emoji` / `type` / `topics` / `published` / `publication_name` へ写す |
| emoji | `category` から自動決定（`--emoji 🚢` で上書き） |
| type | `category` から `tech` / `idea` を決定（`team` のみ `idea`） |
| topics | `tags` を `config/zenn.json` の `tag_to_topic` で変換、重複除去、**5件超は切り詰めて警告** |
| published | **常に `false`** で出力（公開は人のレビューを経てから） |
| 本文 | 先頭 H1 を削除（Zenn はタイトルを別に描画するため）、草案テンプレートの著者ブロックを除去 |
| 著者欄 | UTM付きリンクのフッタを付与（文面は `config/zenn.json` の `footer`） |
| 出力先 | `articles/<slug>.md`（`slug` は Zenn 制約 `a-z0-9 - _` の12〜50文字。満たさなければエラー） |
| 草案メタ | `stage` などは**持ち込まない**（草案との対応は slug で辿る） |

主なオプション: `--dry-run`（標準出力に出すだけ）、`--topics aws,ecs,cicd`、`--emoji`、`--type`、`--slug`、`--force`（上書き）。

### Step 3. 検証とプレビュー

```bash
python3 scripts/validate_zenn.py
npm install   # 初回のみ
npm run preview
```

`validate_zenn.py` が見るもの: slug 制約 / emoji 1文字 / type / topics 1〜5件 / published の真偽値 / `publication_name` の一致 / 社内URL・認証情報らしい文字列 / 本文分量（警告）。
`published: true` の記事には、`TODO` や `〇〇` などの置換漏れが残っていないかも見る。

> PR を出したら `python3 scripts/sync_stage.py` を実行し、草案側の `stage` を `review` にしておく。
> レビュー中の記事は PR ブランチ上にしかないため、これが main から状態を追う唯一の手がかりになる。

### Step 4. `published: false` のまま PR

```bash
git switch -c article/<slug>
git add articles/<slug>.md
git commit -m "article: <タイトル>（published: false）"
git push -u origin article/<slug>
gh pr create --base main --title "Tech Blog: <タイトル>"
```

push した時点で **Zenn がそのブランチを下書きとしてデプロイする**（デプロイ履歴にブランチ名で出る）。CI（`.github/workflows/zenn-validate.yml`）が `validate_zenn.py` を回す。

**公開予定日はこの時点で PR のタイトルに書いておく**（例: `Tech Blog（12/16 公開予定）: <タイトル>`）。frontmatter の `published_at` は、予約するとき（Step 6）に `published: true` と一緒に入れる。

> ⚠️ **`published: false` のまま `published_at` を書かない。** Zenn は「公開予約する場合は、publishedにtrueを指定してください」としてそのデプロイを中断する。PR ブランチなら下書きが更新されず、main なら**デプロイ全体が止まる**（2026-11 に main で起きた）。`validate_zenn.py` がエラーで止める。

> ⚠️ **PR の本文も public である。** 公開に前提条件がある記事（社内の修正が終わってから出す、など）でも、本文に前提条件の中身を書かない。
> 書くのは「公開の前提条件を著者が確かめてから merge する」の1行だけにし、中身はネタ管理先に置く（AGENTS.md §2）。

**この PR で見るのは技術面だけ**（変換が正しいか、機密情報ガードを通ったか、CI が通ったか）。

### Step 5. Zenn でレビュー（merge不要）

1. レビューページ（`https://zenn.dev/articles/<slug>/review`）の「レビュアーを追加する」でレビュー担当を設定。レビュー担当の個人名はリポジトリ（PR本文・コミット・草案）に書かない

   > ⚠️ 編集画面（✏️）の右サイドバーからも追加できるが、**公開済み記事の編集画面は使わない。**
   > 同じパネルに「公開する」トグルがあり、パネルを開いたときに配置がずれて誤ってオフにしかけたことがある（2026-10）。
   > レビューページには公開トグルが無いので、誤操作の余地が無い。
2. レビュー担当は `https://zenn.dev/articles/<slug>/review` で行単位にコメント（無料プランは1記事3件まで）
3. 見た目だけ見せたい相手には ▶（プレビュー）→ 「このページを共有」でURLを渡す

| 共有範囲 | 誰が見られるか |
|---|---|
| **Publicationメンバー**（既定） | Stock Tech Blog のメンバーのみ |
| **リンクを知っている全員** | URL を渡した相手（Zenn アカウント不要） |

指摘の反映は **`articles/<slug>.md` を直して PR ブランチに push** する。push ごとに下書きが更新されるので、レビューはそのまま続けられる。

> 本文に手を入れたら、**草案（`articles/drafts/`）にも同じ修正を反映する。** 反映しないと、次に `draft_to_zenn.py` で再変換したときに修正が消える。

> ⚠️ Zenn の編集画面で本文や `published` を直さない。次のデプロイでリポジトリの内容に巻き戻る（画面上にも「この画面での編集は上書きされます」と警告が出る）。

### Step 6. 公開

Zenn レビューで承認が出たら、同じ PR に `published: true` のコミットを積んで merge する。**merge が公開のトリガー**（main のデプロイで初めて公開される）。

```bash
sed -i '' 's/^published: false$/published: true/' articles/<slug>.md
git commit -am "publish: <タイトル>" && git push
```

main に merge された時点で Zenn へデプロイ = 公開。公開後は main で索引を再生成する。

```bash
git switch main && git pull
python3 scripts/update_index.py     # articles/published/INDEX.md を再生成
git commit -am "docs: 公開済み索引を更新" && git push
```

> ⚠️ **`articles/published/INDEX.md` を公開PRの中で書き換えない。**
> 全記事が同じ表に1行ずつ追記するため、公開PRを2本以上並行させると必ず衝突する。
> 索引は公開PRから外し、merge 後に main で再生成する。

公開後、`python3 scripts/sync_stage.py` を実行し、草案の `stage` を `published`、`published_url` を記入する（main の公開状態を読んで自動で書き換える）。

> 予約するときは、`published: true` と同じコミットで `published_at: "YYYY-MM-DD HH:MM"`（JST）を入れる。未来日時なら merge で予約投稿になる。予約するのは公開する週の水曜分の1本だけで、その週の月曜に merge する（公開日の当日には merge しない。§5.1）。

## 3.1 公開済み記事を直す

誤字修正、内容の追補、リンク切れの対応。公開後の修正は必ず発生する。

```bash
git switch main && git pull
git switch -c update/<slug>-<内容>          # 例: update/postgres-counterarguments
# articles/<slug>.md と articles/drafts/<草案> の両方を直す
python3 scripts/validate_zenn.py
git commit -am "docs(article): <何を直したか>" && git push -u origin update/<slug>-<内容>
gh pr create --base main --title "📝 更新: <タイトル>（公開済み記事の更新）"
```

merge すると Zenn 上の記事が更新される（新規公開ではない）。`published: true` のままにする。

| 状況 | やり方 |
|---|---|
| **まだ merge していない記事** | 既存の PR にコミットを積む（`article/<slug>` ブランチ） |
| **公開済み記事の更新** | **新しい PR を作る**（`update/<slug>-<内容>` ブランチ） |

> ⚠️ **merge 済みの PR は再オープンできない。** GitHub でできるのは Revert だけである。
> 「Restore branch」でブランチは戻せるが、PR は MERGED のまま。公開済み記事の修正は必ず新しい PR になる。

> ⚠️ `articles/published/INDEX.md` は触らない。公開状態が変わらない更新では索引も変わらない。

**草案も同じ内容に直す。** 直さないと、次に `draft_to_zenn.py` で再変換したときに修正が消える。

## 3.2 複数本をまとめて書くとき

ネタ出しから数本まとめて草案を書く場合は、PR を2種類に分ける。

| PR | 置くもの | 役割 |
|---|---|---|
| **草案PR**（1本） | `articles/drafts/`・`images/<slug>/`・`scripts/eyecatch/<slug>.py` | 草案の執筆とCTOレビュー。merge しても何も公開されない |
| **公開PR**（記事ごとに1本） | `articles/<slug>.md`（+ その記事の画像） | Zenn の下書き・体裁レビュー・予約公開（§3 Step 4〜6） |

**同じ `articles/<slug>.md` を2つのPRに置かない。** 草案PRで変換を試した記事を公開PRへ移したら、草案PRからは外す。
両方に残すと `published` の値が食い違い、どちらかを merge した時点で他方が衝突する（2026-10 に実際に起きた）。

### 公開順の決め方

公開PRを並べるときは、順番を先に決めてから公開予定日を週1本ずつ割り当て、PR のタイトルに書く。ここで決めるのは予定であり、`published_at` を入れて Zenn に予約するのは公開する週の月曜に、その週の1本だけ（§5.1）。順番の観点は次の3つ。

| 観点 | 置き方 |
|---|---|
| 時事性 | 世の中で話題になっている領域（セキュリティなど）や、古くなりやすい題材を前に置く |
| 重さの緩急 | 重い技術記事が続かないよう、軽い記事を間に挟む |
| 公開の前提条件 | 前提条件がある記事（社内の修正完了後に出す、など）は、条件を満たす見込みの日より後ろに置く |

## 4. 誰が何を決めるか

| 判断 | 担当 |
|---|---|
| 何を書くか・公開してよいか | CTO（ネタ管理先の観点ルールと、非公開の判定オントロジー） |
| 体裁・校正 | マーケティング広報チームのレビュー担当（**Zenn のレビュー機能**で実施） |
| `published: true` への変更 | 承認後に起案者が実施（AIエージェントは行わない） |
| 記事の削除・非公開化 | Zenn ダッシュボードから人が実施（リポジトリからの削除では消えない） |

## 5. 著者欄の UTM 付きリンク

`config/zenn.json` の `footer` が全記事のフッタを決める。現在の設定:

```
?utm_source=zenn&utm_medium=referral&utm_campaign=stock_tech_blog&utm_content=<slug>
```

| パラメータ | 値 | 理由 |
|---|---|---|
| `utm_source` | `zenn` | 流入元のプラットフォーム |
| `utm_medium` | `referral` | **GA4 のチャネル分類に合わせるため。** `techblog` のような独自値を入れると GA4 の既定チャネルグループに一致せず「Unassigned」に落ちる |
| `utm_campaign` | `stock_tech_blog` | 施策単位で固定。Tech Blog 全体の流入をまとめて見られる |
| `utm_content` | `<slug>` | 記事ごとの内訳。どの記事が効いたかを campaign の中で分解できる |

リンク先は2つ。フッタ文面ごと `config/zenn.json` の `footer.template` で管理している。

| リンク | 遷移先 | 備考 |
|---|---|---|
| Stock | `https://www.stock-app.info/` | チームの情報を最も簡単に管理できるツール |
| ナレカン | `https://www.narekan.info/` | ナレッジを育て企業ポテンシャルを開放するツール |
| 採用 | `https://www.stock-inc.co.jp/recruit/` | Tech Blog の目的（採用力向上）に直結する導線 |

> リンク先は `https://www.stock-app.jp/`（アプリ本体）ではなく `.info` のサービスサイトを使う。前者は既ログインユーザーがアプリにリダイレクトされる。

> Pro プランなら Publication の「PRバナー」機能で記事ページ下部にバナーを出せるが、現在は無料プランのため本文フッタで担保している。

## 5.1 予約投稿とレートリミット（まとめて公開しようとすると弾かれる）

frontmatter に `published_at: "YYYY-MM-DD HH:MM"`（JST）を書き、`published: true` で merge すると予約投稿になる。Zenn 側で「公開予約中 / MM/DD HH:MM に公開予定」と表示されれば成立している。

**ただし記事の投稿数には Zenn のレートリミットがある。** 判定は「**直近24時間以内の投稿数（投稿予約中を含む）**」で、上限値は不正防止のため非公開（[FAQ](https://zenn.dev/faq/rate-limit)）。

上限を超えた分は**デプロイが失敗するのではなく、その記事だけ黙って下書きのまま残る**。リポジトリ側は `published: true` なので、GitHub を見ても気づけない。デプロイ履歴に次のお知らせが出る。

> 次の記事は投稿数の上限に達したためデプロイされませんでした: `<slug>`, `<slug>`, ...

実測（2026-09-01）: 8本を同時に merge したところ、通ったのは2本のみで6本が弾かれた。

**運用**

- **公開する週の月曜に、その週の水曜分の1本だけを予約する。** 公開予約中の記事も、公開されるまで枠を使い続ける。予約を1本抱えている間に2本目を merge すると、24時間以上たっても弾かれ続けた（2026-11 実測）。月曜に入れれば、予約を抱えるのは水曜の公開までの2日間だけになる
- **公開日（水曜）の当日に次の記事を merge しない。** 9:00 に公開された記事が直近24時間の枠を使っているため、同じ日の merge は弾かれる。Zenn の画面から予約を入れても同じだった（2026-12-09 実測）
- **翌週以降の記事は予約しない。** 公開予定日を PR のタイトルに書くだけにし、`published: false` のまま `published_at` も入れない（入れるとデプロイが中断する。§3 Step 4）
- **新しい公開PRを merge する前に、[記事の管理](https://zenn.dev/dashboard)で「下書き」のまま残っている `published: true` の記事が無いかを確かめる。** 弾かれた記事が残っていると、同じデプロイで新しい記事と枠を取り合い、slug の辞書順で先の方が通る
- 弾かれた場合は、抱えている予約が公開されてから**手動デプロイ**（GitHub連携 → リポジトリ設定 → 手動デプロイ → main）する。リポジトリ側が `published: true` なら、通った時点で予約投稿になる（`published_at` が過ぎていれば即時公開）
- 抱えている予約の公開を待てない場合（弾かれた記事の公開日が先に来る、など）は、**予約を外す push と、そのあとの手動デプロイの2段**で通す（2026-11 実測）
  1. 予約中の記事を main で `published: false` に戻し、`published_at` も外して push する。このデプロイで予約は外れるが、同じデプロイの中では弾かれた記事はまだ通らない
  2. デプロイ履歴でそのデプロイが終わったのを確かめてから、手動デプロイする。ここで弾かれた記事が通る
  3. 外した記事は、通した記事の公開から24時間以上たってから、`published: true` と `published_at` を戻して予約し直す
- **merge しただけで安心しない。** [記事の管理](https://zenn.dev/dashboard)で「公開予約中」になっているかを必ず確認する
- **予約を Zenn の画面（予約スイッチと日時）で入れない。** 画面での設定は次のデプロイでリポジトリの内容に上書きされ、レートリミットに当たったときも黙って外れる。予約日はリポジトリの `published_at` だけで管理する

## 6. その他

- 記事内に画像を使う場合は `images/<slug>/` 配下に置き、`![](/images/<slug>/foo.png)` で参照する。
- 記事ごとのイメージ図（ドット絵）は `images/<slug>/overview.png` に置き、`scripts/eyecatch/<slug>.py` で生成する。方針は AGENTS.md §5.8。
- `books/.gitkeep` は、Zenn のデプロイ時に出る「booksディレクトリが見つかりませんでした」の通知を止めるためのもの（本は運用しない）。
