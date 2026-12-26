# Exact Set Cover Benchmark (Python) 署名つき提出レポート（233、231 再構築の後続）

- slug: `u-luna-dev-exact-set-cover-benchmark-python-1efc1918`
- 報酬 $2.01、締切 2026-12-29 01:00 JST（`deadlines.entries_close` = `2026-12-28T16:00:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/233`、ブランチ `maint/exact-set-cover-benchmark-submit-233`
- 作業ファイル（リポジトリ外・mode 700）: `~/claude-queue/artifacts/exact-set-cover-benchmark-233/`

## 結論: 署名つき提出を 1 回だけ行い、受理された（stage checked）

- **submission id: `01a2b100-193b-727f-a5ff-9330dd460ad5`**
- サイト受領時刻: **2026-12-26T06:18:23.413Z**（15:18:23 JST）
- ステータス: **stage `checked`**（round 1 の validity check をすべて通過、dev phase の採点中）
- サイト判定: `repo_owner` pass、`account_wallet` pass（§9）

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: Cursor 同梱 v24.22.1（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（shin9898、credentials あり、§2） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. 提出対象コミット | `ac48589…` が origin に存在、tree は 3 ファイル（§4） |
| 4. requirements / kit 照合 | open・entry_fee null・bundle_sha256 3 者一致（§5） |
| 5. GitHub About | 読み戻し OK（設定変更なし、§6） |
| 6. bundle | R11 レシピで作成（§7） |
| 7. kit check | 17 pass / 0 fail / 5 skip、rc=0（§8） |
| 8. submit | **1 回**、HTTP 202、stage checked（§9） |

## 1. 環境ゲート（受け入れ基準 2）

Node のインストールとバージョン変更はしていない。判定時刻 2026-12-26T06:15:58Z。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | なし |
| `/opt/homebrew/opt/node*`、`/opt/homebrew/opt/node@24`、`/opt/homebrew/bin/node` | なし |
| `/usr/local/opt/node*` | なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格・未使用） |

make.fun との CLI 通信は `NODE_USE_ENV_PROXY=1 <Cursor 同梱 node v24.22.1> cli/makefun.mjs …` として sandbox 内で実行した。requirements と kit の取得には `curl` を使った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを見た。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-26T06:16:18Z
- 判定方法: 本バウンティ向けに再取得した kit（§5）の CLI（`cli/makefun.mjs` sha256 `76191066f75119be9a8a37bf9ebadda52f7df4f121aa4253537e7a57d1186a8c`）で、読み取り専用の `status --competition <slug>` を実行した。`HOME=/Users/apple/claude-queue` を渡し、保存済み credentials は CLI 自身に読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。認証が要る quota 情報が返った
  - `entries made 0 (kept: 0)`、`left today 8 of 8`、`left under the hard limit 40 of 40`、`can submit now yes`
  - 「この版への提出はまだない」という前提と一致した（229 は submit 0 回）

## 4. 提出対象（受け入れ基準 1、非機能要件「サイズ」）

- 提出対象の完全な SHA: **`ac485890574a02e30d2e6fcc1ba80c7b2beb5272`**（`build: submission tree without 227 report (main.py, LICENSE, README.md only)`）
- origin に存在することの確認:
  - `git ls-remote origin` → `refs/heads/maint/exact-set-cover-benchmark-rebuild-231` の先端は `34c45d30599594a021ef295218359359650a3259`（231 のレポートコミット。**提出対象にしない**）。その親が `ac48589`
  - `git branch -r --contains ac48589…` → `origin/maint/exact-set-cover-benchmark-rebuild-231`
  - GitHub API `repos/shin9898/exact-set-cover-benchmark/commits/<sha>` が同じ SHA を返した
  - 提出後のサイト判定 `commit_in_repo` も pass（§9）
- 本ブランチの HEAD（本レポートのコミット）やレポートコミット `34c45d3` は提出に使っていない
- 提出 tree（`git ls-tree -r -l ac48589`）: **3 files**

| path | bytes | blob |
|---|---|---|
| `LICENSE` | 1,095 | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` |
| `README.md` | 2,614 | `018c21302d5de43954024051de9030afd31d6ddd` |
| `main.py` | 9,674 | `5a97a5a2ecd8aa0fb85431980bd4ee771889b38e` |

- サイズ実測: 合計 13,383 B（kit check `snapshot` / `entry_size` と一致）、`git archive ac48589 | gzip -9 | wc -c` → 4,596 B
- blob は 229 で記録した `dd75e92` の 3 ファイルと同一。227 レポート途中版は tree に入っていない

### 231 からの DEBT: 履歴に残る 227 レポート途中版の影響

- `ac48589` の祖先（`6340be2`、`8c340db`）には 227 レポート途中版が残っている
- bundle は AI transcripts を集めるもので、git 履歴は含まない（`bundle --help`: "Collect the AI transcripts of a repository"）。提出物の snapshot は commit の tree だけで、kit check の `snapshot` は `3 files, 13,383 bytes` だった
- サイトが履歴を読むのは `committed_secret` だけで、結果は pass（`no secret was submitted for this competition, so no value to find in its history`）
- 結論: 影響なし

## 5. requirements と kit（受け入れ基準 3）

- 取得時刻: 2026-12-26T06:16:04Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-28T16:00:00.000Z`。確認時点で締切前
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、application/gzip、9,332,420 bytes
  - kit.tgz sha256 `3995f102fa29e50324425063f447551135aeed959c5563f004b5104954d177e5`（ヘッダー `x-kit-tarball-sha256` と一致、229 の記録とも同じ）

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` |

**3 者一致**。227・229 の記録とも一致した。末尾の表記揺れは完全な値 `…5247e143` で確定する。kit check も `kit … dev: verified 19 files` を返した。

## 6. GitHub About（受け入れ基準 3、設定変更なし）

- 読み戻し（2026-12-26T06:16:29Z、`/usr/local/bin/gh repo view shin9898/exact-set-cover-benchmark --json homepageUrl,repositoryTopics,visibility,description,createdAt`）:
  - `homepageUrl` = `https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918`
  - `repositoryTopics` = `[makefun]`
  - `visibility` = `PUBLIC`
  - `description` = `Exact Set Cover Benchmark (Python) solver for make.fun`
  - `createdAt` = `2026-12-26T02:48:57Z`
- 期待どおり。設定は変えていない。サイト判定 `repo_about` も pass（`ai-agents`、`bounties` の topic は推奨のみ）

## 7. bundle（受け入れ基準 4、正典 R11 レシピ）

`--session` には 227 の実装セッション `37ef879f-b3a0-4102-9ebd-bbe7b7f6c844.jsonl` を指定した。先頭の指示が「あなたは実装担当の Claude Code です」で、227 のプロジェクトディレクトリにある 2 本のうちの 1 本。もう 1 本の `00ada209…` はレビュー担当のセッションなので指定していない。`--parent-session` は付けていない。225 にならい、bundle にだけは `HOME` の上書きを付けていない。

```
cd <kit>
NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs bundle --repo ~/claude-queue/worktrees/233 \
  --session ~/.claude/projects/-Users-apple-claude-queue-worktrees-227/37ef879f-b3a0-4102-9ebd-bbe7b7f6c844.jsonl \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --prompt-via "the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt --no-warp-local \
  --out ~/claude-queue/artifacts/exact-set-cover-benchmark-233/bundle.tar.gz   # 先に同じ引数＋ --dry-run で確認
```

- dry-run（06:16:46Z）: rc=0、`instruction files: collected (55 files)`、`dry run: nothing written`
- 本番（06:17:12Z）: rc=0、`wrote bundle.tar.gz (15801596 bytes, sha256 9c733261414cfbfab6e66d20e5a9a1a74ee411e2b806b777c5c18b8381a4f864)`
- sessions 5 本（dry-run と本番で同じ構成）:
  - `--session` の 1 本: `37ef879f…`（227 実装、77 turns、whole file）
  - repository に一致した 3 本: 229 実装 `ad5c43f3…`（20 turns）、229 レビュー `d23834af…`（4 turns）、本セッション `ba4782a5…`
  - discovery が足した 1 本: 227 レビュー `00ada209…`（5 turns）。理由は `worked in /Users/apple/claude-queue/worktrees/227 on files this build read from there: README.md, docs/audits/…report-227.md, main.py, …`
  - 231 のセッション（`bf3ee1bd…`、`7bfc5722…`）は discovery に含まれなかった。指示どおり追加指定はしていない。thinking 系 check はすべて pass した（§8）
  - ほかに context sessions 8 本（`~/tools/workbench` などの開幕前セッション。証拠には数えない。warning の内容は 225 と同じ）
- 自動除去: email 19、home path 3113、username 1264、credential 34、personal details（--redact）10
- run record: prompt（other, via …）、system prompt in-session、instruction files collected (55)、MCP none

## 8. kit check（受け入れ基準 4）— 全項目 pass

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs check --kit . \
  --repo ~/claude-queue/worktrees/233 --commit ac485890574a02e30d2e6fcc1ba80c7b2beb5272 \
  --transcripts ~/claude-queue/artifacts/exact-set-cover-benchmark-233/bundle.tar.gz
```

実行時刻 2026-12-26T06:17:28Z、**rc=0**。最後の 2 行:

```
17 passed, 0 failed, 5 skipped, 5 checked at submission
ok: every check run here passes; the rest are the site's at submission
```

| 結果 | 項目 | 要旨 |
|---|---|---|
| pass | competition_open | 開幕 2026-12-24T13:30:09Z と締切 2026-12-28T16:00:00Z の間 |
| pass | snapshot | `3 files, 13,383 bytes at ac485890…` |
| pass | license_osi | `SPDX-License-Identifier: MIT` |
| pass | entrypoint | main.py at the root → python3.13 |
| skip | strategy_note | 求められていない |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun`（`{referral_code}` を埋めていなくても pass。227 の記録を裏付けた） |
| pass | entry_size | 3 files 13383 bytes（上限 1 MiB） |
| pass | entry_source | 3 files とも source text |
| skip | committed_secret | `--dotenv` なし（サイト側で pass、§9） |
| pass | transcripts_present / transcripts_recorded | 5 sessions |
| pass | thinking_wellformed | 291 messages、tool result 145、結果のない tool call 1 |
| pass | thinking_in_window | 387 timestamps がすべて窓内 |
| skip | thinking_committed | check 時点では未署名（submit 時にサイトで pass、§9） |
| pass | **thinking_reproduces** | **327/330 行（99.0%: 327 authored, 0 pasted）**、30% 以上が必要。main.py は 305 authored lines |
| skip | thinking_on_task | task terms なし |
| pass | thinking_turns | 66 turns（5 以上が必要） |
| pass | thinking_priced | 121 usage records |
| pass | **thinking_revised** | **`the entrypoint main.py takes its final content from 16 messages that write or edit it, at least 2 required`** |
| skip | thinking_fresh | GitHub repo のため beacon なし |
| pass | transcripts_run_record | run record が upload と一致（instruction files collected (55)） |
| pass | thinking_own_work | 327/330 行が agent 自身の記述。他 entry・download 由来は 0 |
| at submission | repo_public / repo_owner / repo_created_after_open / commit_in_repo / duplicate_snapshot | サイト側で submit 時に判定（§9 ですべて pass） |

- 231 からの DEBT「提出コミットを 231 のセッションが作ったことが thinking 系に影響しないか」: 影響なし。main.py の最終内容は 227 セッションの 16 messages から来ていると判定され、`thinking_revised`・`thinking_reproduces` とも pass した
- note: `gitleaks is not installed`（built-in ルールだけで redact。サイト側でも gitleaks が走る）
- 採点（grade-local）は行っていない。コード変更がなく、check が全項目 pass したため（指示書どおり）

## 9. submit（受け入れ基準 5）— 1 回だけ実行

現行 CLI は、保存済み keypair では自動署名しない。225 の実績どおり keypair.json の**パスだけ**を `--keypair` に渡し、ファイルは CLI 自身に読ませた。

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs submit \
  --competition u-luna-dev-exact-set-cover-benchmark-python-1efc1918 \
  --repo-url https://github.com/shin9898/exact-set-cover-benchmark \
  --commit ac485890574a02e30d2e6fcc1ba80c7b2beb5272 \
  --bundle ~/claude-queue/artifacts/exact-set-cover-benchmark-233/bundle.tar.gz --kit . \
  --keypair ~/claude-queue/.makefun/keypair.json
```

- 実行: 2026-12-26T06:17:42Z 開始 → 06:18:42Z 終了、rc=0
- 結果: `accepted (HTTP 202): submission 01a2b100-193b-727f-a5ff-9330dd460ad5`
- **submission id: `01a2b100-193b-727f-a5ff-9330dd460ad5`**
- サイト受領時刻（receipt `server_time`）: **2026-12-26T06:18:23.413Z**（15:18:23 JST）
- receipt の `repo` = `https://github.com/shin9898/exact-set-cover-benchmark`、`commit` = `ac485890574a02e30d2e6fcc1ba80c7b2beb5272`
- サイトが付けた表示名: `Ideal Photon BWY5J`
- 署名: 支払い先 wallet（`BKDW…5nz8`）で署名、`entry_signature` pass（issued 2026-12-26T06:17:50.649Z）
- CLI の 30 秒待機内の判定: `passed its checks (stage checked)`
- claim code は出力されたが、本人以外に見せないものなのでレポートには書いていない（`status --submission` で再表示できる）

### サイト判定（`status --submission 01a2b100-… --json`、2026-12-26T06:18:48Z、読み取り専用）

- **stage = `checked`**、outcome = null、round 1、problem = null
- next_steps: `Round 1 passed every validity check, and its grading on the dev phase is under way. Poll this status.`

| 結果 | 項目 | 要旨（原文） |
|---|---|---|
| pass | **account_wallet** | `wallet BKDW…5nz8, which signed the entry, is one of the account's entry wallets (2 in all)` |
| pass | **repo_owner** | `shin9898/exact-set-cover-benchmark is owned by your GitHub login shin9898` |
| pass | competition_open / quota / form | 締切内・quota 内・form 正常 |
| pass | entry_signature | 支払い先 wallet で署名 |
| pass | repo_public / license_osi | public・MIT |
| pass | repo_created_after_open | 作成 2026-12-26T02:48:57Z（開幕後） |
| pass | commit_in_repo | `ac485890… is on a branch of shin9898/exact-set-cover-benchmark` |
| pass | duplicate_snapshot | 他アカウントの既存 entry と重複なし |
| pass | sponsor_self_entry / entry_size / entry_source / committed_secret / security_audit | 問題なし |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun` |
| pass | repo_about | website が make.fun、topic makefun（`ai-agents`、`bounties` は推奨のみ） |
| pass | transcripts_present / transcripts_recorded / thinking_wellformed / thinking_in_window | 5 sessions・387 timestamps 窓内 |
| pass | **thinking_committed** | 署名済み entry message が upload の Transcripts sha256 `9c733261…f864` を名指し |
| pass | **thinking_reproduces** | 327/330（99.0%） |
| pass | thinking_turns / thinking_priced | 66 turns・121 usage records |
| pass | **thinking_revised** | main.py の最終内容は 16 messages から |
| pass | transcripts_run_record / thinking_own_work | 一致・327/330 自作 |
| skip | thinking_on_task / thinking_fresh | 対象外 |

この版への提出は本チケットの 1 回のみ。2 回目は行わない。

## 10. 227・231 からの引き継ぎ（記録のみ、本チケットでは手を付けていない）

- DEBT（227）: `main.py` は出力ディレクトリが無いと例外で止まる。本番環境には `/output` があるはずで、実害は小さい
- 速度: 参照解（0.073s CPU）より遅い可能性がある、という 227 の自己評価（最適化は範囲外）。採点結果は stage checked の後、dev phase で出る
- README の `{referral_code}` は埋めていない。`repo_readme` は kit check・サイト判定とも pass した

## 11. 指示書との食い違い・気づき

1. 231 のセッションは bundle の discovery に入らなかった（231 の worktree が削除済みのためとみられる）。指示書の想定どおり `--session` は 227 だけを指定した。thinking 系はすべて pass したので、実害はない
2. discovery は 227 のレビューセッションと 229 の 2 セッションも自動で加えた。証拠として読まれ、check はすべて pass した
3. 環境ゲートの探索では、ChatGPT 同梱の Node v24.22.1 も見つかった。前例どおり Cursor 同梱を使った

## 12. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。CLI には `HOME` と keypair のパスを渡し、値は CLI 自身が読んだ。本レポートには API キー、鍵の値、claim code、redact.txt の中身を含めていない。wallet アドレスは先頭と末尾の 4 文字だけを書いた。64 桁の hex は sha256、40 桁の hex はコミット SHA と blob である。
