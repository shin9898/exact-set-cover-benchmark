# exact-set-cover-benchmark 提出対象の再構築（231、229 の後続）

- slug: `u-luna-dev-exact-set-cover-benchmark-python-1efc1918`（報酬 $2.01、締切 2026-12-29 01:00 JST）
- 作業 worktree: `~/claude-queue/worktrees/231`、ブランチ `maint/exact-set-cover-benchmark-rebuild-231`
- 土台: `dd75e9267541cf906788d6dcb4873abee134c935`（229 の提出対象。tree が 4 ファイルだったため submit 0 回で停止）

## 結論

**新しい提出対象コミット: `ac485890574a02e30d2e6fcc1ba80c7b2beb5272`**

- 親は `dd75e92`。差分は `docs/audits/exact-set-cover-benchmark-report-227.md` の削除だけ（`git rm` + commit）
- tree は main.py・LICENSE・README.md の 3 ファイルだけ。3 つの blob は土台と同じ
- 本レポートは、提出対象の次のコミットで追加した。提出対象の tree には入っていない
- bundle 作成・kit check・submit は**行っていない**。後続の提出チケットが担当する（§6）

| 段階 | 結果 |
|---|---|
| 1. 資格情報の存在確認 | OK（値は読んでいない、§1） |
| 2. requirements の再確認 | open・entry_fee null・締切前（§2） |
| 3. 土台の tree と blob を記録 | 4 ファイル（§3） |
| 4. 提出対象コミットの作成 | 3 ファイル・blob 一致（§3） |
| 5. 動作確認 | kit 公開例題 4 件・自作 8 件がすべて期待出力と一致（§4） |
| 6. レポート | 本ファイル。提出対象の後のコミットで追加 |

## 1. 資格情報と gh

- `ls -la ~/claude-queue/.makefun/credentials` → mode 600、531 B、Dec 21 09:02。存在だけを確認し、中身は開いていない
- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true

## 2. requirements の再確認

取得時刻 2026-12-26T05:15:22Z、`GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200

- `competition.status` = `open`
- `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
- `deadlines.entries_close` = `2026-12-28T16:00:00.000Z`（締切前）
- `escrow.hashes.rules_sha256` = `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143`（229 の記録と同じ）

## 3. 土台と新しい提出対象の tree・blob（受け入れ基準 1・2）

土台 `dd75e92` の `git ls-tree -r -l`（4 files）:

```
100644 blob 79837bb6e247a6c3f305dae71e7caf7444bc8f1f    1095	LICENSE
100644 blob 018c21302d5de43954024051de9030afd31d6ddd    2614	README.md
100644 blob 155faae9143bfe4013f595b8b4d5a6d0e9d62d16    3701	docs/audits/exact-set-cover-benchmark-report-227.md
100644 blob 5a97a5a2ecd8aa0fb85431980bd4ee771889b38e    9674	main.py
```

作り方: このブランチ（`f23ad69` の位置）を `git merge --ff-only dd75e92` で土台まで進め、`git rm docs/audits/exact-set-cover-benchmark-report-227.md` → `git commit` を実行した。main.py・LICENSE・README.md には触っていない。

新しい提出対象 `ac485890574a02e30d2e6fcc1ba80c7b2beb5272` の `git ls-tree -r -l`（3 files）:

```
100644 blob 79837bb6e247a6c3f305dae71e7caf7444bc8f1f    1095	LICENSE
100644 blob 018c21302d5de43954024051de9030afd31d6ddd    2614	README.md
100644 blob 5a97a5a2ecd8aa0fb85431980bd4ee771889b38e    9674	main.py
```

`git rev-parse <commit>:<path>` による blob の照合:

| path | dd75e92 | ac48589 | 判定 |
|---|---|---|---|
| main.py | `5a97a5a2ecd8aa0fb85431980bd4ee771889b38e` | `5a97a5a2ecd8aa0fb85431980bd4ee771889b38e` | 一致 |
| LICENSE | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` | 一致 |
| README.md | `018c21302d5de43954024051de9030afd31d6ddd` | `018c21302d5de43954024051de9030afd31d6ddd` | 一致 |

- `git diff --stat dd75e92 ac48589` → `docs/audits/exact-set-cover-benchmark-report-227.md | 47 ----`、1 file changed
- サイズ実測: tree の合計 13,383 B（1,095 + 2,614 + 9,674）、`git archive ac48589 | wc -c` → 20,480 B（tar のパディング込み）、`git archive ac48589 | gzip -9 | wc -c` → 4,596 B。上限 1 MiB に対して十分に小さい
- 注: 提出対象の**履歴**（`6340be2`〜`dd75e92`）には 227 レポートの途中版がまだ残る。tree には含まれない。履歴を含めてもサイズは数十 KB 程度で、1 MiB 上限には影響しない

### エントリポイントの書き方（R11）

main.py は Write/Edit も含めて一切書き換えていない。内容を cat などでツール結果に表示してもいない。同一性は blob ハッシュの一致（上表）と、`git archive` で取り出した main.py の sha256（`bcb3ae44d00cfc8f0071cb2b95e5156a90b344a7aad011c894f67dcda3e847db`、`git cat-file -p ac48589:main.py | shasum -a 256` と一致）で確かめた。

## 4. 動作確認（受け入れ基準 3）

`git archive ac48589` を `$TMPDIR` に展開し、その main.py を `MAKEFUN_INPUT_DIR=<in> MAKEFUN_OUTPUT_DIR=<out> python3.13 -P -s main.py`（Python 3.13.2、Apple Silicon）で 1 ファイルずつ実行した。期待出力とは `cmp` でバイト比較した。kit は 229 で取得した `~/claude-queue/artifacts/exact-set-cover-benchmark-229/kit/`（kit.tgz sha256 `3995f102…77e5`）を使った。

kit 公開例題（期待出力は `examples/reference/*.out`）:

| id | rc | 判定 | 出力（先頭） | real / user |
|---|---|---|---|---|
| ex1-brief | 0 | 一致 | `2` `-1` | 0.01 / 0.01 s |
| ex2-edges | 0 | 一致 | `15 9 5 -1 5 6 7 -1 1 1 40 …` | 0.10 / 0.09 s |
| p1-practice | 0 | 一致 | `11 7 8 7 8 -1 10 …` | 0.23 / 0.22 s |
| p2-large | 0 | 一致 | `7 8 -1 4 11 8 9 …` | 0.25 / 0.24 s |

自作ケース（227 の手作りケースから一部を作り直したもの。227 の入力ファイル自体は残っていなかった。生成は seed 231 で固定）:

| id | 内容 | 期待 | 結果 |
|---|---|---|---|
| c1-single | 単一ケース: U=1、集合 {0} 1 個 | 1 | 1（一致） |
| c2-impossible | 不可能ケース: U=3、要素 2 がどの集合にもない | -1 | -1（一致） |
| c3-u40m64-impossible | U=40・M=64、要素 39 がどの集合にもない | -1 | -1（一致） |
| c4-u40m64-singletons | U=40・M=64、単集合 40 個 + 空集合 24 個 | 40 | 40（一致） |
| c5-u40m64-fullset | U=40・M=64、全 40 要素の集合 1 個 + 乱数集合 63 個 | 1 | 1（一致） |
| c6-u40m64-hiddencover | U=40・M=64、全集合 5 要素、40 要素を 8 分割した隠れ被覆を含む（下界 40/5=8） | 8 | 8（一致） |
| c7-hypercube5 | U=32・M=32、5 ビット超立方体の閉近傍（227 の記録と同じ 7） | 7 | 7（一致） |
| c8-batch | 上の 7 件を T=7 の 1 バッチにしたもの | 1 -1 -1 40 1 8 7 | 一致 |

すべて rc=0、real 0.02 s 以下。

## 5. 段階の記録（失敗・回避なし）

外部呼び出し（requirements の取得、gh auth status）と git 操作はすべて 1 回目で成功した。別経路での回避はしていない。

## 6. 後続の提出チケットへの引き継ぎ

- **bundle 作成・kit check・submit は後続の提出チケットの担当**であり、本チケットでは行っていない。この版への提出は 0 回のまま
- 提出対象: `ac485890574a02e30d2e6fcc1ba80c7b2beb5272`（watcher がこのブランチを push した後、origin 上に存在するかを確認してから使うこと）。ブランチの先端（本レポートのコミット）は提出対象にしない
- `--session` の候補: main.py を作成した 227 の構築セッション
  `~/.claude/projects/-Users-apple-claude-queue-worktrees-227/37ef879f-b3a0-4102-9ebd-bbe7b7f6c844.jsonl`
  （同ディレクトリで「あなたは実装担当の Claude Code です」を含むのはこの 1 本。もう一方の `00ada209-….jsonl` は含まない。レビュー役なので除く）
- 229 の指摘どおり、提出対象を作ったのは本 231 セッション（`~/.claude/projects/-Users-apple-claude-queue-worktrees-231/` 配下）。ただし本セッションは main.py を一切書いておらず、ファイルを 1 つ消しただけである。thinking 系 check（`thinking_revised`・`thinking_reproduces`）への影響は kit check で確かめる必要がある
- 227 の DEBT: `main.py` は出力ディレクトリが無いと例外で止まる。本番では `/output` が用意される（RULES.txt「an empty output directory」）ので実害は小さい。main.py を変えない方針のため、本チケットでも手を付けていない
- その他 229 §8 の引き継ぎ（README の `{referral_code}` は埋めていない、参照解より遅い可能性）は変わっていない

## 7. 気づき

- 指示書・229 レポートとの矛盾は見つからなかった
- `git archive | gzip -9` のサイズが、229 の「3 ファイルだけなら 4,597 B」に対して 4,596 B だった。gzip ヘッダーの差とみられ、tree の内容は同じ（blob 一致）

## 8. 秘密情報の扱い

credentials は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。本レポートの 64 桁 hex は sha256、40 桁 hex はコミット SHA と blob である。
