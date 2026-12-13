# 教科書の独立ビルド・共通Pages公開

Pagesを公開の正本とする。4系統5冊の個別PR検証とmainの差分公開を区別する。

| 系統 | URL |
|---|---|
| 教科書ライブラリ | / |
| 場の量子論 | /qft/（旧章・PDFのルートURLも維持） |
| 数理論理学 | /logic/ |
| 宇宙物理二巻 | /cosmic/ と /cosmic-physics/ |
| ニュートリノ | /neutrino/ |

mainでは対象原稿・個別workflowの入力ハッシュを照合し、同じリポジトリのmain祖先コミット上で個別ビルド成功・期限内のActions artifactを再利用する。直近100件の完了済みmain共通CIと既知の復旧元（46251738352、46254819143）を検索する。全体CIが失敗しても個別ビルド成功なら再利用可。PR生成物は本番再利用しない。該当成果物なし・期限切れの場合のみ個別ビルド。全5冊の必須HTML/PDFと衝突を検査して単一Pages artifactへ組み立てる。

一部ビルド失敗時、検証済み旧版があれば保持し他の成功版を公開する。旧版がなければ既存Pagesを上書きしない。部分公開はCI失敗を明示する。textbook-versions.json で各系統の実際の原稿コミット、入力ハッシュ、要求ハッシュ、current/fallback、再利用方式、artifact_runを確認する。textbook-version.txt は組立要求コミット。

初回本番run 46254819143はRelease作成403で失敗した。2026-11-29のユーザー方針によりReleaseへの保存・取得・版別PDF作成を廃止する。既存Releaseは削除しない。手動全冊再生成は force_rebuild=true。検証は python3 scripts/test_publish_textbooks.py。本番公開の成功例は末尾の実績を参照する。実際の部分公開障害の挙動は発生時にCIログとmanifestで確認する。

## ポータルの追加・更新
`textbook_portal/catalog.json` に教科書の表示情報を登録し、`index.template.html` でレイアウトを管理する。公開時に `scripts/render_textbook_portal.py site` が全教材のリンクを検査し、ルートindex.htmlを生成する。QFTは専用 /qft/ と旧深層リンクの互換コピーを維持する。新教材追加時は個別workflow、公開BOOKS・JOB_NAMESと共通workflowのjob/paths、カタログを合わせて更新する。カタログだけの変更は教科書の再ビルドを発生させない。

各冊のHTML入口・章ページ（main要素のあるページ）とQFT旧深層URLには、ポータル生成時に「← 教科書ライブラリへ戻る」を挿入する。ページの階層に合わせた相対リンクで、JavaScript不要。再利用artifactにも適用し、教科書自体の再ビルド・PDF変更は不要。ポータル自身とmainのない補助HTMLは対象外。重複・リンクの相対パス・全冊入口を回帰試験で確認する。

## ビルドの全体像

```mermaid
flowchart TD
  A[原稿qmd・設定・図生成コード] --> B[個別CI: 原稿検査・Quarto render]
  B --> C[HTML・PDF・品質診断artifact]
  C --> D[PRの最新headを検証してmainに統合]
  D --> E[共通CI: plan・入力ハッシュ照合]
  E --> F[未変更系統のartifact再利用]
  E --> G[必要な系統だけworkflow_call]
  F --> H[assemble: 5冊を検査・統合]
  G --> H
  H --> I[ライブラリ生成・戻りリンク・版情報]
  I --> J[単一Pages artifact・deploy]
  J --> K[公開URL・版確認・report]
```

PRの原稿変更は対象系統の個別workflow、共通公開コード・カタログ・テンプレート変更は共通workflowのPR検証を起動する。PRで公開はしない。mainで対象パスが変更されたときと手動実行時に共通公開workflowを実行する。個別workflowはmainの重複pushビルドを行わない。文書だけの変更は現在のpathsフィルタでは教材ビルドを起動しない。

## 個別workflowと生成物の対応（2026-11-29時点）

| 系統 | workflow（.github/workflows/以下） | 書籍artifact | 診断artifact |
|---|---|---|---|
| 場の量子論 | qft-book.yml | qft-book | qft-quality |
| 数理論理学 | build_logic_book.yml | logic-book | logic-quality |
| 宇宙物理二巻 | astrophysics-book.yml | cosmic-romance-book、cosmic-physics-book | cosmic-romance-figure-review（前編） |
| ニュートリノ | neutrino-matter-book.yml | neutrino-matter-book | 専用診断artifact未設定 |

個別workflowは workflow_call / pull_request / workflow_dispatch に対応。共通公開は歴史的なファイル名の `.github/workflows/build_qft_book.yml`（表示名「教科書差分ビルド・Pages公開」）が正本。名前が似ていてもQFT単独CIとは別。

## ローカルでの再現手順

必要環境はQuarto、Python、各教材のrequirements、LuaLaTeX・日本語TeX・Noto CJKフォント。SVG変換や公式動画の静止画抽出、PDF検査には教材に応じてlibrsvg2-bin、ffmpeg、poppler-utils、Pillowなどを使用する。Ubuntuの実際の導入コマンドは個別workflowを参照する。QFT・論理学・ニュートリノはPython 3.12、Quarto 1.7.34、Ubuntu 24.04を指定。宇宙物理はubuntu-latestとQuarto setupの既定版を使用しており、全教材で同一バージョン固定済みではない。

各教材のディレクトリで、requirementsや図生成・原稿検査の有無に合わせて実行する。

```bash
# 例: 場の量子論（依存環境を構築済みの状態）
cd physics_tower/12_quantum_field_theory
python3 -m pip install -r requirements.txt
python3 scripts/check.py
quarto render
python3 scripts/check_rendered.py
# _book/index.html と _book/qft.pdf を確認
```

```bash
# 例: 宇宙物理前編（日本語TeX、Pillow等を導入済み）
cd physics_tower/astrophysics_and_cosmology/volume_1
python3 scripts/fetch_images.py
quarto render
python3 scripts/check_figures.py
python3 scripts/check_pdf_layout.py
python3 scripts/check_html.py
# PlaywrightとChromeが利用可能な環境
python3 scripts/check_html.py --browser
```

前編にはpre-renderの画像取得処理も設定されている。ニュートリノでは `scripts/leptogenesis.py --output figures` を原稿検査の前に実行する。ローカルブラウザやTeX環境がない場合は個別Actionsの成果物を取得して検査し、未実行のローカル試験を成功と記録しない。

## 品質検査と合格条件

| 段階 | 必須検査・診断の例 | 限界 |
|---|---|---|
| 原稿 | scripts/check.py、章構造、数値・数式検算（教材ごと） | 全定理・全文の正しさを保証しない |
| 生成 | HTML入口・PDF実体、Quarto render | 見た目や理解しやすさは別 |
| 図版 | 宇宙前編の公式全件取得、HTML ID/参照、画像形式、PDF図番号一致 | キャプションの存在は図の全体表示を保証しない |
| PDF | 全ページ画像化、文字座標、疎なページ候補 | 文字抽出で見えない切断や図の品質を見逃し得る |
| HTML | 内部ファイル・アンカー、画像復号、390/820/1280px表示診断 | 外部リンク、検索・テーマ操作、Safari実機は別 |
| 目視 | 全体縮小一覧、代表ページ、問題箇所の高解像度画像 | 実際に見た範囲だけを合格とする |
| 公開 | assemble、ポータル、公開URL、版情報、report | 各リンクの実ブラウザ操作や外部文献の到達性は別 |

continue-on-error の診断はworkflow全体が緑でも失敗し得る。ステップ、診断JSON、ログ、画像を実際に確認する。宇宙前編のcheck_pdf_layout.pyは座標候補を出す診断であり、候補数が正でも単独でCIを失敗させる設計ではない。一方、check_figures.pyの図番号・参照エラー、公式図版完全性、check_html.pyの静的内部リンクエラーはCI失敗となる。これらは前編の実装であり、後編や他教材で同等の検査が全て実装済みとはみなさない。

## 差分公開・版管理の詳細

- plan: `scripts/publish_textbooks.py plan` が4系統それぞれの教材ディレクトリ全体と個別workflowのGit tree/blobからSHA-256のfingerprintを計算する。READMEやREVIEWなど教材ディレクトリ内の文書変更もfingerprintに影響する。ポータルだけの変更は影響しない。
- 再利用元はmain上の共通workflowの完了runで、要求コミットの祖先、個別job成功、書籍artifact全点が期限内、fingerprint一致を要求する。全体runが失敗でも成功した個別jobは再利用可能。PRの成果物は本番に流用しない。
- assemble: `scripts/publish_textbooks.py assemble` が必要なartifactをghで取得し、必須HTML/PDF、PDFヘッダー、symlink、配置衝突、由来のfingerprintを検証。旧QFTのルートURLを保持し専用/qft/にもコピーする。
- ポータル: `scripts/render_textbook_portal.py site` がカタログとBOOKSの一致・入口・PDF・重複IDを検査してトップページを生成。各main付きHTMLへ階層に応じた戻りリンクを挿入する。旧版保持時はカードに旧版と表示する。
- deploy: mainのみ単一のPages deploy。公開の `textbook-version.txt` が要求コミットと一致することと各冊の入口・PDFをcurlで検査。reportでfallbackを失敗として明示する。

公開manifestの読み方：

| フィールド | 意味 |
|---|---|
| requested_commit | サイト全体の組立要求コミット |
| books.<系統>.source_sha | 実際に採用した書籍原稿のコミット |
| fingerprint / requested_fingerprint | 採用版 / 要求版の入力ハッシュ |
| status | current（要求版）/ fallback（旧版保持） |
| mode | planで選択したartifact再利用またはbuild |
| artifact_run | 採用した書籍のActions run |

サイト全体のrequested_commitが最新でも個別冊子がfallbackの場合がある。公開確認では両方を見る。

## 新教材をライブラリに追加する手順

1. 教材ディレクトリとQuarto設定、固有のPDF名、個別workflow、原稿検査を作る。
2. publish_textbooks.pyのBOOKS・JOB_NAMESへ登録し、他教材と衝突しない公開サブパス・artifact名を決める。
3. 共通workflowのpaths・plan outputs・個別workflow_call job・assembleのneedsとRESULT環境変数・deployのURL検査を更新する。
4. textbook_portal/catalog.jsonへタイトル・概要・読者層・進捗・HTML/PDFパスを登録する。配色を増やす場合はテンプレートと許容色も更新する。
5. `python3 scripts/test_publish_textbooks.py` を実行し、回帰試験を追加・更新する。共通PR CIで組立と戻りリンクを検証する。
6. 最新headのCI成功後にmainへ統合し、公開run・manifest・トップページと各冊の入口を確認する。生成物の直接コミットや新規Release作成は不要。

## 障害対応の手順と実例

| 症状 | 調査・対応 |
|---|---|
| CI失敗 | 対象headとrun/jobを確認し、最初に失敗したステップとログから原因を特定する。無関係な教材を修正しない |
| 日本語TeXやAPTの失敗 | 個別workflowの導入パッケージとTeX命令を確認する。QFT等で実施した不要なMicrosoft APTソースの除外は署名検証を無効化しない |
| 外部公式画像403・欠落 | 配布元、ライセンス、元画像の取得経路を確認。宇宙前編では同一NASA動画から静止画を抽出する予備経路を実装。別画像で黙って代用せず、実画像・キャプション・クレジットを確認する |
| PDFの表やノンブルが用紙外 | 日本語PDFの余白・列幅を見直す。宇宙前編はincludefoot/footskipとLaTeX限定の表列幅フィルタで修正 |
| PDFの図下部・キャプション切断 | 文字座標候補0でも発生する。図番号の欠落、該当ページの拡大画像を確認。必要な箇所だけLaTeX限定改ページを追加し、HTMLを変えずに再検査する |
| HTMLの横はみ出し | 390px等の診断JSON・スクリーンショットを確認し、表・画像の幅を修正。内部リンクと表示を再検査 |
| artifact期限切れ・入力差分 | 対象系統を再ビルド。未検証のPR成果物を本番流用しない |
| 一部教材のビルド失敗 | mainでは検証済み旧版がある場合のみ保持。他の成功版は公開しreportで失敗を明示。旧版なし、検証不合格なら既存Pagesを上書きしない |
| Release作成403 | 現運用では新規Releaseへの依存を廃止。成功した個別artifactを再利用し、Pagesを正本とする |
| mainとworkの競合 | 両方の変更範囲と共通仕様の差分を確認。他教材の変更を上書きせず統合し、最新headの必要CIを再確認 |

## CI・公開確認のコマンド例

```bash
# リポジトリルート。gh認証済みの場合
python3 scripts/test_publish_textbooks.py
gh pr checks <PR番号>
gh run view <run-id>
gh run view <run-id> --log-failed
gh run download <run-id> -n cosmic-romance-figure-review -D /tmp/cosmic-review
# 必要な場合のみ全冊を強制再ビルド（main）
gh workflow run build_qft_book.yml --ref main -f force_rebuild=true
```

公開情報は [ライブラリ](https://daysulab.github.io/Learning_with_Codex/)、[組立版](https://daysulab.github.io/Learning_with_Codex/textbook-version.txt)、[系統別manifest](https://daysulab.github.io/Learning_with_Codex/textbook-versions.json) を参照。CIの成功・実際に見た成果物・公開先で実際に確認した範囲を区別して記録する。

## 実績と教訓（2026-11-29）

- [46254819143](https://github.com/daysUlab/Learning_with_Codex/actions/runs/46254819143)：Release作成403。個別成功成果物の再利用とRelease依存廃止の契機。
- [46266339479](https://github.com/daysUlab/Learning_with_Codex/actions/runs/46266339479)：全4系統の再ビルドskip、共通組立・ポータル・公開成功。
- [46253111194](https://github.com/daysUlab/Learning_with_Codex/actions/runs/46253111194)：宇宙前編の文字座標候補0、しかし実PDFで図17.2・20.3の切断を確認。自動検査だけでは不十分。
- [46268686435](https://github.com/daysUlab/Learning_with_Codex/actions/runs/46268686435)：修正後の図番号200/200、335ページ、用紙外文字候補0。問題3箇所を拡大目視で確認。
- [PR #157](https://github.com/daysUlab/Learning_with_Codex/pull/157)、[本番run 46271029482](https://github.com/daysUlab/Learning_with_Codex/actions/runs/46271029482)：宇宙物理のみ再ビルド、他3系統再利用。公式39図・HTML200図・PDFキャプション200図、81/81画面診断、公開用HTML109ページへの戻りリンク追加、deploy・公開版確認成功。公開サイト実ブラウザでの往復操作、外部リンク全件到達性、全PDFの高解像度目視は未完了。数値はこのrunの実績であって将来の固定値ではない。

各冊の詳細な内容レビューは教材側のREVIEW.mdを参照し、共通の手順・障害対策だけを本書に集約する。

## 2026-11-30 公開候補昇格方式（移行仕様・上記の旧手順に優先）

- 作業中は work-教材名 に蓄積し、draft PRを維持。pushで変更教材の原稿・数値検査のみ実行する。通常のpushでQuarto/TeXを実行しない。
- 公開承認時はDraft PRをReady for reviewに変更して対象教材の個別workflowを起動する。Ready状態の追加pushでも再実行される。workflow_dispatchは任意の予備経路。PRは同一repo・main向け・work-ブランチに限定し、head SHAを明示checkout・照合する。必須検査の成功・成果物・非ブロッキング診断を確認する。公開時はmerge commitを使用し、候補原稿コミットをmainの祖先として保持する。未承認の候補を本番採用しない。
- main公開は従来の単一Pages assemble/deploy。既存main成果物または同一リポジトリの成功したPR/手動候補CIを、workflowパス・個別job成功・期限内artifact・main祖先・入力fingerprint一致で検証して再利用する。PR候補はさらに原稿コミット確認ステップの成功を要求する。旧PR成果物、fork、未統合コミット、期限切れは採用しない。未公開の候補はfallbackにしない。一度公開された候補は公開manifestとrun・原稿コミット・ハッシュを照合できる場合のみ既公開版として保持する。期限切れ・一致なしは対象教材のみ再生成する。
- 宇宙物理前編（cosmic）と後編（cosmic_physics）を別ビルド単位に分割。URLは不変。カタログは textbook_portal/catalog/ の教材別JSONに分離。公開共通PRは回帰試験のみ、mainでのみ組立・公開する。旧版保持の条件と公開manifestの照合は維持する。
- fingerprint v2は各冊の入力ファイルと個別workflowを対象にし、直下の管理文書だけ除外する。旧版artifactは移行時のfallbackに利用できる。初回はworkflow・fingerprint変更のため再ビルドが発生し得る。成果物はActions artifact（期限あり）に保持し、公開manifestのrunを探索ヒントにする。新規Release・生成物の原稿ブランチ保存はしない。
- 新規教材の登録は別PRで個別CI・公開BOOKS・カタログ・共通workflowを整合させる。既存の執筆PRは勝手に変更しない。

### PR状態による公開候補起動（2026-11-30追補）

- Draftで通常push→軽量CI。公開承認後にReady for review→対象個別フルCI。追加修正は原則Draftに戻してpushし、改めてReadyにする。手動起動を必須にしない。一時起動workflowは不要。
- PRイベントでは仮マージコミットでなくPR headを明示checkoutし、git rev-parseで一致を検査し、PR仮マージコミットとheadの個別workflowも完全一致させる。異なる場合は対象ブランチへmainの基盤変更を取り込んでから再検証する。APIのrun head・同一repo・main向けPR・成功jobのコミット確認ステップ・artifact有効期限・main祖先・入力一致を検証して本番採用。
- 指定された起動・checkout・head照合ブロックのみをfingerprint上で正規化し、従来の手動候補と保存済み成果物のハッシュ互換性を維持する。その他のビルド手順変更は従来通りハッシュを変える。共通基盤専用work-publication-*では教材フルCIを起動しない。

## 第6冊：日常の意思決定と行動最適化の登録

- 公開キー `decision`、入力 `math_tower/everyday_decision_optimization/`、個別 `everyday-decision-book.yml`、artifact `everyday-decision-book`、共通job `decision / build`。
- `/decision/` と `/decision/everyday-decision.pdf`、カタログ `textbook_portal/catalog/06-decision.json`。QFT旧URL・他5冊のキー・入力ハッシュは変更しない。
- この登録PRは教材本体PR #172の最新候補のReady for reviewまたは互換性が確認された手動CI・生成物品質検査成功を確認し、教材本体をmerge commitでmainへ統合した後にのみマージする。先に登録をマージすると未承認原稿のビルドが始まるため禁止。登録PRの回帰試験が成功しても教材の品質検査に代用しない。


## 第7冊：集合論から学ぶデータベース理論の登録

- 公開キー `database`、入力 `db_tower/05_database_theory/`、個別 `database-theory-book.yml`、artifact `database-theory-book`、共通job `database / build`。
- 公開先 `/database-theory/` と `/database-theory/database-theory.pdf`、カタログ `textbook_portal/catalog/07-database.json`。既存6冊のキー・入力・URLを変更しない。
- 書籍本体PR #163の最新候補CI・生成物品質を確認し、merge commitで本体をmainへ統合した後のみ本登録PRをマージする。登録の先行マージは禁止。登録PRは共通回帰試験のみ。個別workflowは本体と完全一致させる。軽量原稿検査を共通レジストリに登録し、書籍本体統合後に暫定専用source workflowを撤去する。

- 本体PR #163は2026-12-01、最終候補CI 46586155687（head 92c28e0ccb42acb5f7a311bf4ba60748f5874120）全項目成功・生成物確認後にmerge commit cb9e29dde7a21d539e6163f01e58f05c79d9f9efで統合。HTML27、PDF239ページ、81画面条件、用紙外文字0、全122節。前版との全ページ描画比較はp12のみ変更、修正ページを目視確認。書籍artifact 15457377073。登録の最新回帰試験と本番manifestを確認する。

## 第8冊：文化的教養と美意識の登録

- 公開キー `culture`、入力 `humanities_tower/cultural_literacy_and_aesthetics/`、個別 `cultural-literacy-book.yml`、artifact `cultural-literacy-book`、共通job `culture / build`。
- 公開先 `/culture/` と `/culture/cultural-literacy.pdf`、カタログ `textbook_portal/catalog/08-culture.json`。既存7冊のキー・パス・入力ハッシュを維持する。
- 本体PR #179の最新headの公開候補CI・生成物検査を確認し、merge commitで本体をmainに統合した後にのみ本登録PRをマージする。登録側の個別workflowは本体と完全一致を要求する。共通軽量検査に登録し、暫定専用source workflowは本体統合後に撤去する。

## 第9冊：会話と雑談の科学・実践の登録（準備）

- 公開キー `conversation`、入力 `humanities_tower/conversation_and_small_talk/`、個別 `conversation-book.yml`、artifact `conversation-book`、共通job `conversation / build`。
- 公開先 `/conversation/`、`/conversation/conversation-and-small-talk.pdf`、カタログ `textbook_portal/catalog/09-conversation.json`。既存8冊のキー・パス・入力ハッシュは維持。
- 本体PR #182はDraft。利用者の公開承認後にReady化し、最新headの原稿検査、Quarto生成、HTML内部リンク・PDF・表示診断と実際の成果物を確認してmerge commitで統合する。本登録PRはその後にのみマージする。登録PRのCI成功は本体の品質検査に代用しない。個別workflowは本体PRと同一内容を維持する。本体統合後、共通軽量検査登録の反映と暫定専用source workflowの整理を確認する。


## 第10冊：高校生向けLean・形式数学の登録（準備）

- 公開キー `lean_formal`、入力 `logic_tower/07_lean_and_formal_mathematics/`、個別 `lean-formal-mathematics-book.yml`、artifact `lean-formal-mathematics-book`、共通job `lean_formal / build`。
- 公開先 `/lean-formal-mathematics/` と `/lean-formal-mathematics/lean-formal-mathematics.pdf`、カタログ `textbook_portal/catalog/10-lean-formal.json`。既存9冊のキー・パス・入力ハッシュを維持する。
- 本体PR #184の最新headの公開候補CI、生成物の実物確認を終え、merge commitで本体をmainに統合した後にのみ登録PRをマージする。登録のCI成功を本体の品質検査に代用しない。個別workflowは本体と同一内容とする。本体統合後、共通軽量検査登録の反映と暫定専用source workflowの整理を確認する。

## 第11冊：住空間設計の科学（登録準備）

- 公開キー `interior`、入力 `humanities_tower/interior_design/`、個別 `interior-design-book.yml`、artifact `interior-design-book`、共通job `interior / build`。
- 公開先 `/interior-design/` と `/interior-design/interior-design.pdf`、カタログ `textbook_portal/catalog/11-interior-design.json`。既存10冊のキー・パス・入力ハッシュを維持する。
- 本体PR #187の最新headの公開候補CI・生成物・匿名化メタデータを確認し、merge commitで本体をmainに統合した後にのみ本登録PRをマージする。個別workflowは本体と完全一致させる。初版では既存のテーマ専用軽量source jobを維持し、共通レジストリへの移行は別途検討する。
