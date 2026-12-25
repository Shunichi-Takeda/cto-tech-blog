# ~/.claude/ に置く歯止め（第4回）
- まず、標準の設定 `permissions.deny` で足りるかを見る（記事のとおり）
- `stop.py` は、止めた理由と次にすることを、文で返したいときの形。`.env` と `git push` を止める。24通りの入力の結果は、同じフォルダの `inputs.txt`
- `settings.json` の `hooks` に、次を足す

      "PreToolUse": [ { "matcher": "*", "hooks": [ { "type": "command", "onFailure": "block", "command": "python3 ~/.claude/hooks/stop.py || exit 2" } ] } ]

- 通るもの: `prod.env`、`cat .en*`、`grep -r KEY .`、中で push するスクリプト。自分自身と `settings.json` の書き換えも止めない。うっかり用で、守りの壁ではない
