# 日常の意思決定と行動最適化

駐車場の探索から災害時の避難まで、確率・数理モデル・シミュレーションで考える。高校数学から学ぶ独立Quarto教科書（全18章・原稿最終点検実施済み、最新統合CI・生成物確認待ち）。

- [設計・全18章目次](DESIGN.md)
- [進捗](PROGRESS.md)
- [レビュー](REVIEW.md)
- [はじめに](index.qmd)
- [第1章](chapters/01_parking.qmd)
- [第2章](chapters/02_probability.qmd)
- [第3章](chapters/03_optimal_stopping.qmd)
- [第4章](chapters/04_stochastic_process.qmd)
- [第5章](chapters/05_multilevel_search.qmd)
- [第6章](chapters/06_monte_carlo.qmd)
- [第7章](chapters/07_dynamic_programming.qmd)
- [第8章](chapters/08_partial_observation.qmd)
- [第9章](chapters/09_robust_optimization.qmd)
- [第10章](chapters/10_queues_and_routes.qmd)
- [第11章](chapters/11_scheduling.qmd)
- [第12章](chapters/12_model_validation.qmd)
- [第13章](chapters/13_safety_constraints.qmd)
- [第14章](chapters/14_family_and_travel.qmd)
- [第15章](chapters/15_home_resources.qmd)
- [第16章](chapters/16_flood_deadlines.qmd)
- [第17章](chapters/17_compound_disasters.qmd)
- [第18章](chapters/18_synthesis.qmd)
- [学習ロードマップ](roadmap.qmd)
- [用語集](glossary.qmd)
- [数式索引](formula_index.qmd)
- [駐車研究再現コード](research/parking/README.md)
- [研究横断監査](research/RESEARCH_REVIEW.md)

## 再現
Python 3.12、Node.js 18以上、Quarto 1.7.34、LuaLaTeX、日本語TeX、Noto CJK、librsvg2-bin、poppler-utils が必要。
```sh
python3 scripts/check.py
python3 scripts/check_parking.py
python3 scripts/decision_models.py
python3 scripts/everyday_models.py
python3 scripts/disaster_models.py
python3 scripts/final_models.py
quarto render
python3 scripts/check_rendered.py
```
生成先は _book/index.html と _book/everyday-decision.pdf。通常pushは軽量CIで原稿・数値検査のみ。個別フルビルドは公開承認後のReady for reviewで起動する。公開登録はPR #174でmain統合済み。改訂版は新Draft PRで制作し、公開承認まで統合しない。

在宅資源研究の独立再現：`node research/disaster/verify_phase2.js`（架空条件・570数値照合）。詳細は [再現手順](research/disaster/README.md)。

家族分散・外出先の独立再現：`python3 research/disaster/verify_phase1.py`、`node research/disaster/verify_phase3.js`（架空条件、詳細は再現手順）。

水害・複合災害の独立再現：`node research/disaster/verify_phase4.js`、`node research/disaster/verify_phase5.js`（架空条件。詳細は再現手順）。

## 公開候補前の確認

原稿段階の最終点検：18章、76本文節、95演習・解答、33図、52用語、27代表式。最新の全体検査とHTML/PDF表示の合格は別判定。公開承認後に個別フルCIの成果物を取得し、全PDFページの縮小画像と問題箇所拡大、HTMLの390/820/1280px幅・数式・図表・章移動・索引を確認する。PDFの縮小画像は取得済み成果物を別ディレクトリに置き `pdftoppm -r 35 -png everyday-decision.pdf page` で生成できる。生成物・診断画像は原稿ブランチにコミットしない。共通公開登録は別PR。実災害数値の公開本文への採用は保留。

実読改訂：巻頭の[条件別の研究結果](index.qmd)を先に読み、関心のある章へ進む。7枚の比較図は本文の表から `python3 scripts/generate_overview.py` で再生成する。

各節は解決したい具体的な問いから始める。他の教材の履修を前提とせず、章末で得られた計算結果を判断に結び直す。

本文33図は日本語ラベルと読み取り説明を持つ。巻頭の比較図はこれと別に7図。公開候補では巻頭の全ページスクリーンショットも確認する。
