# 集合論から学ぶデータベース理論

関係モデル・正規化・SQL・データ基盤設計。全24章初稿・全24章原稿自己一次レビュー完了。横断レビュー反映・公開候補検査前。

[学習ロードマップ・索引](study_guide.qmd) / [設計](DESIGN.md) / [進捗](PROGRESS.md) / [レビュー](REVIEW.md) / [第1章](chapters/01_relations.qmd) / [第2章](chapters/02_functions_predicates.qmd) / [第3章](chapters/03_relational_algebra.qmd) / [第4章](chapters/04_relational_calculus_sql.qmd) / [第5章](chapters/05_keys.qmd) / [第6章](chapters/06_functional_dependencies.qmd) / [第7章](chapters/07_armstrong.qmd) / [第8章](chapters/08_closure_cover.qmd) / [第9章](chapters/09_normalization.qmd) / [第10章](chapters/10_bcnf.qmd) / [第11章](chapters/11_lossless_chase.qmd) / [第12章](chapters/12_synthesis_decomposition.qmd) / [第13章](chapters/13_mvd_jd.qmd) / [第14章](chapters/14_model_limits.qmd) / [第15章](chapters/15_query_plans.qmd) / [第16章](chapters/16_indexes.qmd) / [第17章](chapters/17_join_optimization.qmd) / [第18章](chapters/18_transactions.qmd) / [第19章](chapters/19_recovery_mvcc.qmd) / [第20章](chapters/20_manufacturing.qmd) / [第21章](chapters/21_schema_sql.qmd) / [第22章](chapters/22_dimensional.qmd) / [第23章](chapters/23_lakehouse.qmd) / [第24章](chapters/24_capstone.qmd)

## ローカルビルド
Python 3.12、Quarto 1.7.34、日本語LuaLaTeX、Noto CJK、librsvg2-bin、poppler-utilsを用意する。
```bash
python3 scripts/generate_figures.py
python3 scripts/check.py
quarto render
python3 scripts/check_rendered.py
```
成果物は _book/index.html と _book/database-theory.pdf。生成物はコミットしない。公開予定は /database/（未登録）。制作中は専用ブランチとDraft PRで原稿・数値のみ検査し、公開承認時に候補版を生成する。詳細はDESIGN.mdを参照。
