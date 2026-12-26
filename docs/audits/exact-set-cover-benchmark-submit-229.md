# exact-set-cover-benchmark 署名つき提出（229、227 の後続）

- slug: `u-luna-dev-exact-set-cover-benchmark-python-1efc1918`
- 報酬 $2.01、締切 2026-12-29 01:00 JST（`deadlines.entries_close` = `2026-12-28T16:00:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/229`、ブランチ `maint/exact-set-cover-benchmark-submit-229`
- 作業ファイル（リポジトリ外・mode 700）: `~/claude-queue/artifacts/exact-set-cover-benchmark-229/`

## 結論: submit 0 回で停止した（提出対象の tree が指示書の前提と違うため、判断待ち）

両ゲートは通過し、kit 照合と About の読み戻しも問題なかった。しかし、提出対象 `dd75e9267541cf906788d6dcb4873abee134c935` の tree は **4 ファイル**で、指示書の前提「main.py・LICENSE・README.md の 3 ファイル」と一致しない。4 つ目は 227 の構築レポート `docs/audits/exact-set-cover-benchmark-report-227.md`（作業途中の版）である。

受け入れ基準 1（tree が 3 ファイルだけ）と非機能要件「サイズ: tree（3 ファイルのみ）を厳守」を満たせない。一方で、提出対象を別コミットへ差し替えることも、コード変更もこのチケットでは禁止されている。指示どおり無理に進めず、**bundle 作成・kit check・submit は行わずに止めた**。この版への提出はまだ 0 回のままである。

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: Cursor 同梱 v24.22.1（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（shin9898、credentials あり、§2） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. 提出対象コミット | origin に存在。ただし **tree が 4 ファイル → 停止**（§4） |
| 4. requirements / kit 照合 | open・entry_fee null・bundle_sha256 3 者一致（§5） |
| 5. GitHub About | 読み戻し OK（設定変更なし、§6） |
| 6. bundle | **未実施**（§4 で停止） |
| 7. kit check | **未実施**（同上） |
| 8. submit | **0 回**（同上） |

注: 段階 4・5 は §4 の判定と同じ時間帯に読み取り専用で取得済みだったので、記録として残す。

## 1. 環境ゲート（受け入れ基準 2）

Node のインストールとバージョン変更はしていない。判定時刻 2026-12-26T04:12:39Z。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | なし |
| `/opt/homebrew/opt/node*`、`/opt/homebrew/opt/node@24`、`/opt/homebrew/bin/node` | なし |
| `/usr/local/opt/node*` | なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格・未使用） |

make.fun との CLI 通信（status）は `NODE_USE_ENV_PROXY=1 <Cursor の node v24.22.1> cli/makefun.mjs …` として sandbox 内で実行した。requirements と kit の取得には `curl` を使った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを見た。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-26T04:13:07Z
- 判定方法: 本バウンティ向けに再取得した kit（§5）の CLI（`cli/makefun.mjs` sha256 `76191066f75119be9a8a37bf9ebadda52f7df4f121aa4253537e7a57d1186a8c`、225 と同じ版）で、読み取り専用の `status --competition <slug>` を実行した。`HOME=/Users/apple/claude-queue` を渡し、保存済み credentials は CLI 自身に読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。認証が要る quota 情報が返った
  - `entries made 0 (kept: 0)`、`left today 8 of 8`、`left under the hard limit 40 of 40`、`can submit now yes`
  - 「この版への提出はまだない」という前提と一致した

## 4. 提出対象（受け入れ基準 1）— ここで停止

- `git ls-remote origin` → `refs/heads/maint/exact-set-cover-benchmark-build-227` の先端は `d5cd5d12a6ec39921f1fddd823685c4791d81949`（227 のレポート修正コミット。**提出対象にしない**）
- 提出対象の完全な SHA: **`dd75e9267541cf906788d6dcb4873abee134c935`**（`build: README from readme_template (live badges, bounty link) + MIT LICENSE`）
  - `git branch -r --contains` → `origin/maint/exact-set-cover-benchmark-build-227`
  - GitHub API `repos/shin9898/exact-set-cover-benchmark/commits/<sha>` も同じ SHA を返した（origin に存在）
- 提出 tree（`git ls-tree -r -l dd75e92`）: **4 files**

| path | bytes | blob |
|---|---|---|
| `LICENSE` | 1,095 | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` |
| `README.md` | 2,614 | `018c21302d5de43954024051de9030afd31d6ddd` |
| `docs/audits/exact-set-cover-benchmark-report-227.md` | 3,701 | `155faae9143bfe4013f595b8b4d5a6d0e9d62d16` |
| `main.py` | 9,674 | `5a97a5a2ecd8aa0fb85431980bd4ee771889b38e` |

- サイズ実測: `git archive dd75e92 | gzip -9 | wc -c` → **6,898 B**。参考までに 3 ファイルだけなら 4,597 B
- 原因: 227 はレポートを構築より先にコミットしている（`6340be2 docs: start build report for 227` で追加 → `8c340db` で段階 1〜3 を追記 → その後に main.py の構築コミット群 → `dd75e92`）。そのため `dd75e92` の tree には、レポートの途中版（47 行、`状態: 進行中`、段階 0〜3 まで）が入っている
- 227 側の認識: 227 レポートの段階 2 に「README・LICENSE・本レポートの同梱は問題ない」（size model は repo 1 MiB 上限だけ）とある。227 のレビュー要約も、ファイル一覧の確認は main.py と LICENSE だけを挙げている。一方、本指示書は「tree は 3 ファイル、レポートは提出対象に含めない」を前提にしており、ここが食い違っている

### 停止の理由

- 受け入れ基準 1 は「提出 tree が main.py と LICENSE と README.md の 3 ファイルだけであること」を求める。非機能要件は tree（3 ファイルのみ）の厳守を求める。実際の tree はどちらも満たさない
- 満たすには、レポートを除いた新しいコミットを作って提出対象にする必要がある。これは「ブランチ HEAD やレポートコミットで代替しない」「コード変更は範囲外」「提出対象を差し替えない」に反する
- 「完了条件を満たせない場合は、無理に進めず理由を報告する」に従い、bundle・check・submit の前で止めた。同じ版への提出機会は残っている（締切 2026-12-28T16:00:00Z、quota も残りあり）

### 統括への判断材料（どちらかを選んで後続チケットにする）

1. **4 ファイル tree のまま `dd75e92` を提出してよいと決める**: 227 の記録では、size model は 1 MiB 上限だけで、レポート同梱は採点にも可否にも影響しない。混入しているのは段階 0〜3 の途中版で、227 のレビューで秘密情報なしと確認済みの内容である。その場合は、受け入れ基準 1 と非機能要件の「3 ファイル」を「4 ファイル（227 レポート途中版を含む）」に改めて再投入すればよい。手順は本チケットの §5 以降がそのまま使える
2. **3 ファイルだけのコミットを作る構築チケットを挟む**: `dd75e92` から `docs/audits/…report-227.md` だけを `git rm` したコミットを作って push し、その SHA を提出対象にする。main.py は変わらない。ただし、そのコミットを作るセッションが bundle に入る点と、thinking 系 check（entrypoint main.py の最終内容は 227 セッション由来のまま）への影響は、kit check で確かめる必要がある

推奨は 1。レポートの同梱は採点にも可否にも影響しないことが kit の size model で裏付けられている。2 は手間が 1 チケット分増え、bundle の構成も変わるので、得るものに対してリスクが大きい。

## 5. requirements と kit（受け入れ基準 3）

- 取得時刻: 2026-12-26T04:12:46Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-28T16:00:00.000Z`。確認時点で締切前
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、application/gzip、9,332,420 bytes
  - kit.tgz sha256 `3995f102fa29e50324425063f447551135aeed959c5563f004b5104954d177e5`（ヘッダー `x-kit-tarball-sha256` と一致、227 の記録とも同じ）

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` |

**3 者一致**。227 の記録 `5724ec78…e143` とも一致した（完全な値は上表のとおり）。

## 6. GitHub About（受け入れ基準 3、設定変更なし）

- 読み戻し（2026-12-26T04:13:21Z、`/usr/local/bin/gh repo view shin9898/exact-set-cover-benchmark --json homepageUrl,repositoryTopics,visibility,description,createdAt`）:
  - `homepageUrl` = `https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918`
  - `repositoryTopics` = `[makefun]`
  - `visibility` = `PUBLIC`
  - `description` = `Exact Set Cover Benchmark (Python) solver for make.fun`
  - `createdAt` = `2026-12-26T02:48:57Z`
- 期待どおり。設定は変えていない

## 7. bundle / kit check / submit（受け入れ基準 4・5）— 未実施

§4 で止めたため、いずれも実行していない。そのため次の点は、本チケットでは裏付けられていない。

- kit check の `repo_readme`・`thinking_revised`・`thinking_reproduces` の結果
- サイト判定の `repo_owner`・`account_wallet`

後続チケット用のメモ:

- `--session` 候補は `~/.claude/projects/-Users-apple-claude-queue-worktrees-227/` 配下にある 227 の実装セッション（先頭の指示が「あなたは実装担当の Claude Code です」の 1 本）。レビュー役のセッションは除く
- 手順は 225 と同じでよい。submit では `--keypair <path>` を明示する

## 8. 227 からの引き継ぎ（記録のみ、本チケットでは手を付けていない）

- DEBT: `main.py` は出力ディレクトリが無いと例外で止まる。本番環境には `/output` があるはずで、実害は小さい
- README の `{referral_code}` は 227 で埋めておらず、URL に placeholder は残っていない。`repo_readme` での判定は、上記のとおり未確認
- 速度: 参照解（0.073s CPU）より遅い可能性がある、という 227 の自己評価（最適化は範囲外）

## 9. 指示書との食い違い・気づき

1. **提出 tree のファイル数**: 指示書は「`dd75e92` の tree は main.py・LICENSE・README.md の 3 ファイル（レポートは提出対象に含めない）」とするが、実際は 227 レポートの途中版を含む 4 ファイルだった（§4）
2. 227 の結果ファイルでは、`{referral_code}` が DEBT として「提出チケットで埋めるかどうかを判断」とされている。本指示書は README を変更しない方針なので、それに従った
3. 環境ゲートの探索で、ChatGPT 同梱の Node v24.22.1 も見つかった。前例どおり Cursor 同梱を使った

## 10. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。CLI には `HOME` を渡し、値は CLI 自身が読んだ。本レポートには API キーや鍵の値、redact.txt の中身を含めていない。64 桁の hex は sha256、40 桁の hex はコミット SHA と blob である。
