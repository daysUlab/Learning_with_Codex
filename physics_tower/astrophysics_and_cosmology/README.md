# 数式なしでわかる宇宙のロマン

前編は宇宙の成果を図表で味わい、後編は高校数学からそれを再現する二巻構成。前編26章、後編31章の全57章の初稿を収録。

- [設計](DESIGN.md)
- [156テーマと全57章の目次](research/topics_catalog.md)
- [根拠台帳](research/evidence_registry.md)
- [進捗と次の作業](PROGRESS.md)
- [前編原稿](volume_1/index.qmd)
- [後編原稿](volume_2/index.qmd)

既存の[教科書制作手順](../../TEXTBOOK_WORKFLOW.md)に従う。Quartoと日本語LuaLaTeXがある環境で各巻のディレクトリから quarto render を実行する。全57章の初稿と前編一次レビュー・後編主要内容一括レビューを反映。前後編の7部構成・巻末参照資料を追加。最新CIと目視・公開の状態は進捗を参照。公式観測画像の利用条件は[図版台帳](research/image_registry.md)に記載。ビルド前に Python 3 の取得スクリプトが公式画像をダウンロードするため、初回はインターネット接続が必要。第1〜24章のHTML/PDF個別CI成功（Actions run 46206049225）、PR #145統合済み。NASA図版のうち図11.10・11.11は必須JPEGとし、公式静止画が取得できない場合は同一の公開計算動画からffmpegで抽出する（ローカルビルドでは必要に応じてffmpegを導入）。それ以外の任意図版は取得不可表示を許容するため、CI成功だけでは全図版の実画像取得を保証しない。全テーマの検証・目視レビューは未完了。

## 随時公開

mainへの統合時に共通Pagesワークフローで既存二冊と同時に公開する。以下は既存の公開URL。公開中の章範囲は最新のmainデプロイに依存する。

- 前編HTML：https://daysulab.github.io/Learning_with_Codex/cosmic/
- 前編PDF：https://daysulab.github.io/Learning_with_Codex/cosmic/cosmic-romance.pdf
- 後編HTML：https://daysulab.github.io/Learning_with_Codex/cosmic-physics/
- 後編PDF：https://daysulab.github.io/Learning_with_Codex/cosmic-physics/cosmic-physics.pdf

宇宙物理の独立CIと共通差分ビルドを確認する。Actionsの cosmic-romance-book / cosmic-physics-book から途中版を取得可能。既存QFT・論理学の公開先とRelease運用を変更しない。

- [前後編対応表](volume_2/roadmap.qmd)
- [後編用語・記号集](volume_2/glossary.qmd)
- [主要数式索引](volume_2/formula_index.qmd)
