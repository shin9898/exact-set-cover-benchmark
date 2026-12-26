# Exact Set Cover Benchmark (Python) 構築レポート（チケット227）

- slug: u-luna-dev-exact-set-cover-benchmark-python-1efc1918
- ブランチ: maint/exact-set-cover-benchmark-build-227
- 実施日: 2026-12-26
- 状態: 進行中

## 段階記録

### 0. 前提確認
- リポジトリに CLAUDE.md は無い（tracked: README.md のみ、初期コミット f23ad69）
- `/usr/local/bin/gh auth status`: github.com account shin9898（active）
- `python3 --version`: Python 3.13.2（Mac 側）
- `~/claude-queue/.makefun/credentials`: 存在のみ確認（中身は開いていない）

### 1. requirements / kit 照合（2026-12-26 取得）
- requirements `https://make.fun/api/competitions/<slug>/requirements`: HTTP 200
  - competition.status `open`、harness `program/v1`、entry_fee `null`
  - deadlines.entries_close `2026-12-28T16:00:00.000Z`（締切前）
  - payout_curve total 2.01 USD（1位 1.00 / 2位 0.60 / 3位 0.41）
- kit `https://make.fun/c/<slug>/kit`: HTTP 200、9,332,420 bytes
  - kit tarball sha256 `3995f102fa29e50324425063f447551135aeed959c5563f004b5104954d177e5`（= header x-kit-tarball-sha256）
  - **kit.json bundle_sha256 `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143`**
  - **サイト側 escrow.hashes.rules_sha256 `5724ec78cec02eff382c33de69117f07aaf9463eb8d16424e56260525247e143` → 一致（MATCH）**
  - kit.json: competition = slug、phase dev
- 受付中・締切前・entry_fee null のため続行（kit は $TMPDIR の空ディレクトリに展開、リポジトリには入れていない）

### 2. README 要否と size model
- `how_to_submit.readme_template` は null ではない: live バッジ 3 個（`https://make.fun/badge/<slug>.svg`、
  `.../<slug>/{owner}/{repo}/rank.svg`、`.../reward.svg`）+ bounty ページへのリンク + placeholder
  `{repo}` `{owner}` `{description}` `{run}` `{referral_code}`
- check `repo_readme`（README with make.fun badges）は applies=true → README は build 時点で必須。静的バッジは代替にならない
- size model: RULES「Every entry is in one language with a repo of at most 1 MiB」。上限だけでサイズはスコアに入らない
  （順位は hidden test の CPU 時間）。README・LICENSE・本レポートの同梱は問題ない
- source_only: `ctypes` / `_ctypes` / `cffi` / `ExtensionFileLoader` / `create_dynamic` / `.so` で終わる文字列は禁止（main.py で使わない）

### 3. 入出力仕様の確定（根拠は kit）
- requirements deliverables: `main.py`（repo root、python3.13）と `LICENSE`（OSI）が必須 repo_file
- RULES.txt 冒頭「Entries read a file and write a file, not standard input and standard output」:
  各 run は `/input/<id>.in`（/input の唯一のファイル）を読み `/output/<id>.out` に書く。標準入力は空、標準出力は読まれない
- RULES.txt「Grade locally」: process driver では `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` を渡すので
  「read each variable and fall back to /input or /output」→ そのとおり実装する（入力ディレクトリ内の全 `*.in` を処理）
- 実行: `python3 -P -s main.py`（Python 3.13、-P のため main.py 1 ファイルにまとめる）。Mac の 3.13.2 と同系列
- 入力形式: 1 行目 T（1〜64）、各インスタンス「U M」+ M 行（k と k 個の要素、0..U-1）。空集合は行 `0`
- 出力: 1 インスタンス 1 行、最小数または -1、LF 区切り
- **発見した矛盾**: 指示書は「標準入力から読む」と書くが、kit は file I/O と明記。kit を正として file I/O で実装した
- examples/reference/manifest.json: 4 cases、time_cap_ms 1700
