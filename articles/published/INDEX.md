# 公開済み記事の索引

Zenn へ公開した記事の一覧。**記事ファイル本体は `articles/` 直下から移動しない**（移動・削除しても Zenn 側の記事は消えず、運用が壊れるため）。

**公開日が未来日の記事は予約投稿である**（`published_at` の日時に公開される）。それまで公開URLは開けない。

**この表は手で編集しない。** 公開PRを並行させると衝突するため、merge 後に main で次を実行して再生成する。

```bash
python3 scripts/update_index.py
```

| 公開日 | タイトル | 記事ファイル | 公開URL |
|---|---|---|---|
| 2026-08-27 | PostgreSQLメジャーアップグレードの手順書に、ANALYZEを書き忘れない | [articles/postgres-major-upgrade-checklist.md](../postgres-major-upgrade-checklist.md) | https://zenn.dev/stock_inc/articles/postgres-major-upgrade-checklist |
| 2026-08-27 | そのロールバック、効いていません — ECSタスク定義のリビジョンを戻しても戻らない話 | [articles/ecs-task-definition-rollback-illusion.md](../ecs-task-definition-rollback-illusion.md) | https://zenn.dev/stock_inc/articles/ecs-task-definition-rollback-illusion |
| 2026-09-02 | 完成版を学習させても精度は上がらない — 暗黙知は「作り方」で渡す | [articles/transferring-tacit-knowledge-to-ai.md](../transferring-tacit-knowledge-to-ai.md) | https://zenn.dev/stock_inc/articles/transferring-tacit-knowledge-to-ai |
| 2026-09-09 | 検索ヒット率をLLMで底上げしつつコストを抑える『安価モデル事前スクリーニング』設計 | [articles/cheap-model-prescreening-search.md](../cheap-model-prescreening-search.md) | https://zenn.dev/stock_inc/articles/cheap-model-prescreening-search |
| 2026-09-16 | AIで採用スクリーニングする前に — 個人情報を守る匿名化前処理パイプライン | [articles/anonymization-pipeline-before-ai-screening.md](../anonymization-pipeline-before-ai-screening.md) | https://zenn.dev/stock_inc/articles/anonymization-pipeline-before-ai-screening |
| 2026-09-23 | スキャンPDFのOCRが「読めない」3つの理由 — エンジンを変えても直らない話 | [articles/scanned-pdf-ocr-blind-spots.md](../scanned-pdf-ocr-blind-spots.md) | https://zenn.dev/stock_inc/articles/scanned-pdf-ocr-blind-spots |
| 2026-09-30 | LLMにもEOLがある — モデルを依存ライブラリとして管理する | [articles/llm-model-eol-lifecycle-management.md](../llm-model-eol-lifecycle-management.md) | https://zenn.dev/stock_inc/articles/llm-model-eol-lifecycle-management |
| 2026-10-07 | AI活用の知見をClaude内に閉じ込めない — Claude Codeと実Chromeを『相乗り』させる | [articles/claude-code-chrome-extension-web-output.md](../claude-code-chrome-extension-web-output.md) | https://zenn.dev/stock_inc/articles/claude-code-chrome-extension-web-output |
| 2026-10-14 | AIエージェントが「見えない不具合」をどう見つけたか — PDFの透明テキストレイヤーを可視化で解決した話 | [articles/ai-agent-invisible-ocr-debug.md](../ai-agent-invisible-ocr-debug.md) | https://zenn.dev/stock_inc/articles/ai-agent-invisible-ocr-debug |
| 2026-10-21 | AIエージェントで「報告の手間ゼロ」のデイリーレポートを実現した話 | [articles/ai-agent-daily-report-zero-overhead.md](../ai-agent-daily-report-zero-overhead.md) | https://zenn.dev/stock_inc/articles/ai-agent-daily-report-zero-overhead |
| 2026-10-28 | パッチを当てられない側の脆弱性対応 — 共有サーバーのPHP重大脆弱性を、CDNの手前で止血した | [articles/shared-hosting-php-vuln-l7-stopgap.md](../shared-hosting-php-vuln-l7-stopgap.md) | https://zenn.dev/stock_inc/articles/shared-hosting-php-vuln-l7-stopgap |
| 2026-11-06 | 毎朝のセキュリティ確認をAIに任せたら、判定の基準が「人が動く必要があるか」に変わった | [articles/ai-daily-security-check-criteria.md](../ai-daily-security-check-criteria.md) | https://zenn.dev/stock_inc/articles/ai-daily-security-check-criteria |
| 2026-11-11 | AIは自我を持った — セキュリティインシデント急増を眺めながらの与太話 | [articles/ai-self-awareness-fantasy.md](../ai-self-awareness-fantasy.md) | https://zenn.dev/stock_inc/articles/ai-self-awareness-fantasy |
| 2026-11-18 | ビルドが落ちたものだけが見える — ベースイメージの更新放置は「静かな方」が危ない | [articles/base-image-silent-staleness.md](../base-image-silent-staleness.md) | https://zenn.dev/stock_inc/articles/base-image-silent-staleness |
| 2026-11-25 | AIに開発を任せる前に、AIに会社を教える — 組織ナレッジと、工程を横断させるレビュー | [articles/teach-ai-your-organization.md](../teach-ai-your-organization.md) | https://zenn.dev/stock_inc/articles/teach-ai-your-organization |
| 2026-12-09 | 「検証環境は1つで足りる」を撤回した — 課題ごとに作って消すプレビュー環境 | [articles/per-issue-preview-environments.md](../per-issue-preview-environments.md) | https://zenn.dev/stock_inc/articles/per-issue-preview-environments |
| 2026-12-16 | 自分の会議録音から「偉人の名言」を作らせたら、意外と面白かった | [articles/ai-meigen-from-own-meetings.md](../ai-meigen-from-own-meetings.md) | https://zenn.dev/stock_inc/articles/ai-meigen-from-own-meetings |
| 2026-12-23 | タイムアウトしたはずの検索が、まだディスクを読んでいた — フィルタ付きk-NNの総当たり転落と、1分平均が隠すIOPS飽和 | [articles/filtered-knn-exact-fallback-iops.md](../filtered-knn-exact-fallback-iops.md) | https://zenn.dev/stock_inc/articles/filtered-knn-exact-fallback-iops |
| 2026-12-29 | 「聞いて、待つ」を1行書いたら、AI社員が勝手に進めなくなった｜AI社員の雇い方 1/7 | [articles/ai-employee-one-inbox.md](../ai-employee-one-inbox.md) | https://zenn.dev/stock_inc/articles/ai-employee-one-inbox |
