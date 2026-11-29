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

初回本番run 46254819143はRelease作成403で失敗した。2026-11-29のユーザー方針によりReleaseへの保存・取得・版別PDF作成を廃止する。既存Releaseは削除しない。手動全冊再生成は force_rebuild=true。検証は python3 scripts/test_publish_textbooks.py。初回本番公開・実障害時挙動はCIログで確認する。

## ポータルの追加・更新
`textbook_portal/catalog.json` に教科書の表示情報を登録し、`index.template.html` でレイアウトを管理する。公開時に `scripts/render_textbook_portal.py site` が全教材のリンクを検査し、ルートindex.htmlを生成する。QFTは専用 /qft/ と旧深層リンクの互換コピーを維持する。新教材追加時は個別workflow、公開BOOKS・JOB_NAMESと共通workflowのjob/paths、カタログを合わせて更新する。カタログだけの変更は教科書の再ビルドを発生させない。

各冊のHTML入口・章ページ（main要素のあるページ）とQFT旧深層URLには、ポータル生成時に「← 教科書ライブラリへ戻る」を挿入する。ページの階層に合わせた相対リンクで、JavaScript不要。再利用artifactにも適用し、教科書自体の再ビルド・PDF変更は不要。ポータル自身とmainのない補助HTMLは対象外。重複・リンクの相対パス・全冊入口を回帰試験で確認する。
