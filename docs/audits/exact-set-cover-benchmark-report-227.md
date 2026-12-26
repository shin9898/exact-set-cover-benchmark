# Exact Set Cover Benchmark (Python) 構築レポート（チケット227）

- slug: u-luna-dev-exact-set-cover-benchmark-python-1efc1918
- ブランチ: maint/exact-set-cover-benchmark-build-227
- 実施日: 2026-12-26
- 状態: DONE（build のみ）
- **build commit（提出対象の候補）: `dd75e9267541cf906788d6dcb4873abee134c935`**
  （tree = main.py, LICENSE, README.md, 本レポート）。本レポートの最終化はその後のコミットで入る。
  main.py・README.md・LICENSE は branch HEAD でも同一なので、提出チケットは HEAD を使ってもよい
- **bundle 作成・kit check・署名つき submit は後続の提出チケットの担当**（本チケットでは行っていない。
  kit の bundle_sha256 も提出チケットで再照合する）
- 本チケットで git push はしていない（watcher の担当）
- 発見した矛盾: 指示書は「標準入力から読む」と書くが、kit の RULES.txt は「/input/<id>.in を読み
  /output/<id>.out に書く、標準入力は空・標準出力は読まない」と明記。kit を正として file I/O で実装した（段階 3）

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

### 4. 実装（速度のための方式）
- 表現: 部分集合・未被覆集合はすべて Python int のビットマスク。依存は標準ライブラリの `os` のみ
- 前処理（最適値を変えない縮約を固定点まで反復）: 空集合・重複・他集合に含まれる集合の除去、
  1 つの集合にしか入っていない要素の集合を強制採用、「e を含む集合がすべて f も含む」なら f を除去。
  覆えない要素があれば即 -1
- 探索: 下界から予算 r を 1 ずつ上げる反復深化 DFS。分岐は未被覆の最下位ビット
  （要素は「含む集合の和集合サイズ・次数」の昇順に振り直し、最も覆いにくい要素で分岐）
- 枝刈り:
  - 固定の LP 双対重み（各集合内の重み和 ≤ 1、整数化 Q=2^24）。初期値 1/(その要素を含む最大集合のサイズ) から
    各集合の残り容量で貪欲に引き上げる。任意の状態 u の下界 W(u)/Q を **5 枚のバイト表の引き算 5 回**で計算
  - 根の子ごとに、その部分問題に合わせた双対表を作り直してその部分木で使う（キャッシュ）
  - 互いに集合を共有しない要素の貪欲数（独立要素数）による下界
  - 失敗表 `fail[u]`（u を覆えないと分かった最大の r）を予算をまたいで再利用
  - 兄弟の支配除去（残り v が別の兄弟の残りの上位集合なら捨てる）、子は残り要素数の昇順
  - r=2 の子はインライン判定、その前に「互いに独立な 3 要素」が見つかれば即棄却
  - 上界: 貪欲解。下界 = 上界なら探索しない
- 不採用にした案（p1-practice の search 時間で計測）: 劣勾配法で根の双対を最適化（根のギャップは全件 ≤1 になるが
  深いノードの下界が変わらず 0.226→0.257s）、DFS 内の独立要素判定の削除（0.27s に悪化）、
  子を W(v) 昇順・降順に並べる（0.28s / 0.42s）、深い部分木（r≥3〜6）でも双対表を作り直す（0.24〜0.54s に悪化）、
  r=2 の子への失敗表（誤差程度のため見送り）
- 推移（p1-practice、search 部分のみ）: 初版 0.61s → 双対表 0.23s → 根の子ごとの表・並び順 0.22s → 独立 3 要素判定 0.20s

### 5. 検証記録（入出力形式は段階 3 の kit 根拠どおり、`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` で実行）
- kit 公開例題 4 件: すべてバイト一致（ex1-brief の期待出力 `2` と `-1` を含む / ex2-edges / p1-practice / p2-large）
- 手作り境界ケース 15 件（T=15 の 1 バッチ + 同じ 15 件を T=1 の単独ファイル 15 本、すべて期待値と一致）:
  U=1 単一集合 → 1、U=1 で空集合混在 → 1、U=1 で空集合のみ → -1、要素 2 がどこにもない → -1、
  全 40 要素の集合 1 個 + 乱数集合 63 個 → 1、単集合 40 個 + 空集合 24 個（M=64）→ 40、
  要素 39 を欠く集合 64 個（U=40, M=64）→ -1、重複集合 → 2、U=31 で 32 集合すべて空 → -1、
  8 要素の集合 1 個 → 1、40 要素中 38 要素の集合 1 個 → -1、14 要素の鎖 → 7、半分ずつの 2 集合 → 2、
  13 集合の星 → 13、5 ビット超立方体の閉近傍 → 7
- 乱数テスト（複数ケース T=1〜64）: 独立に書いた BFS オラクル（被覆マスクの幅優先、最短手数）と
  40 バッチ・1,251 インスタンスを比較し全一致（うち -1 は 139 件）
- 上限近傍 U=40・M=64（fixed は M=54）: sizes / chance / neighborhoods / fixed count の 4 種 × 64 インスタンス
  （各 8 件は 1 要素を全集合から抜いた不可能ケース）を生成し、初版コミット 927da8d の探索と出力全一致（-1 は各 8 件）。
  時間（user）sizes 0.44s / chance 0.13s / nbhd 0.22s / fixed 0.15s（初版 0.77 / 0.12 / 0.35 / 0.14）
- 例題の時間（Apple M1、Python 3.13.2、`python3 -P -s main.py`、user、起動込み、3 回）:
  ex1 0.01s / ex2-edges 0.09s / p1-practice 0.22〜0.23s / p2-large 0.24〜0.25s。空プログラムは 0.01s。
  上限 1.7s（wall）には十分収まる。RULES によると参照解は練習バッチで 0.073s CPU（テスト機）なので、参照解より遅い可能性はある
- 禁止語（ctypes / _ctypes / cffi / ExtensionFileLoader / create_dynamic / `.so` 文字列）: main.py で grep 0 件

### 6. README・LICENSE
- README.md は `how_to_submit.readme_template` から作成。placeholder の処理:
  - `{repo}` → exact-set-cover-benchmark、`{owner}` → shin9898（origin `https://github.com/shin9898/exact-set-cover-benchmark.git` から）
  - live バッジ 3 個（画像 + リンク）: `https://make.fun/badge/<slug>.svg`、
    `https://make.fun/badge/<slug>/shin9898/exact-set-cover-benchmark/rank.svg`、`.../reward.svg`
  - bounty ページ `https://make.fun/bounty/<slug>` へのリンク: バッジのリンク先と本文中で計 4 か所
  - `{description}` → 方式の説明文、`{run}` → `MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py`
  - `{referral_code}`: 埋めていない。値の取得には資格情報で API を呼ぶ必要があり、本チケットは資格情報を存在確認のみに限るため。
    テンプレートの `?ref={referral_code}&` を `?` に置き換え、URL に placeholder を残さない形にした
    （repo_readme では推奨項目で拒否理由にならない）。必要なら提出チケットで埋める
  - README 内の `{` は 1 件で、本文の `{0..U-1}`（placeholder ではない）
- repo_readme の必須条件（3 つの live バッジを画像で表示・make.fun へのリンク・バッジ/リンク URL に placeholder なし）を満たす
- LICENSE: 1 行目 `SPDX-License-Identifier: MIT` + MIT 本文
- GitHub About（homepage・topic makefun）は setup223 で設定済み。提出前の再確認は提出チケット

### 7. 書き方（R11）
- main.py: 内容をツール結果に表示せずに、Write（入出力の骨格）→ Edit（縮約）→ Edit（縮約の整理）→ Edit（探索）→
  Edit（兄弟の支配除去・要素順）→ Edit ×3（双対重みの下界）→ Edit（r=2 インライン）→ Edit ×3（部分木ごとの表・並び順・表の高速構築）→
  Edit（独立 3 要素判定）の複数ステップで書いた。cat はしていない。
  途中で Read を 4 回（探索部・双対表部の一部、Edit の位置合わせのため）使ったのは、いずれもその部分を Edit で書いた後
  - 比較用の試作は `$TMPDIR` に別ファイル（sed / python で置換したコピー）で作り、採用しなかった案は `git checkout main.py` で戻した。
    一度だけ、並べ替え案を戻すために python の文字列置換で main.py を直前のコミット内容に戻した
- README.md: Write（バッジ部分と仮の本文）→ Edit（description / run）の 2 ステップ（Write の前に元の 2 行 README を Read）

### 8. サイズ・差分の実測（build commit dd75e92 時点）
- ファイル: LICENSE 1,095 B / README.md 2,614 B / main.py 9,674 B / 本レポート 3,701 B（その時点）
- 合計 17,084 B（上限 1 MiB = 1,048,576 B の約 1.6%）。作業ツリー du 28 KB
- diff f23ad69..dd75e92: 4 files changed, 445 insertions(+), 1 deletion(-)

### セキュリティ
- 資格情報（`~/claude-queue/.makefun/credentials`）は存在確認のみ。値は読んでいない・出力していない・コピーしていない
- `gh auth status` はアカウント名と keyring の記載だけを確認
