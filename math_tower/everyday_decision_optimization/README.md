# 日常の意思決定と行動最適化

駐車場の探索から災害時の避難まで、確率・数理モデル・シミュレーションで考える。高校数学から学ぶ独立Quarto教科書（全18章初稿・自己一次レビュー済み）。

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
生成先は _book/index.html と _book/everyday-decision.pdf。通常pushは軽量CIで原稿・数値検査のみ。個別フルビルドは公開承認時に手動実行する。Pages未登録・公開未確認。登録は別PR、公開承認まではDraft PRで制作を続ける。

在宅資源研究の独立再現：`node research/disaster/verify_phase2.js`（架空条件・570数値照合）。詳細は [再現手順](research/disaster/README.md)。

家族分散・外出先の独立再現：`python3 research/disaster/verify_phase1.py`、`node research/disaster/verify_phase3.js`（架空条件、詳細は再現手順）。

水害・複合災害の独立再現：`node research/disaster/verify_phase4.js`、`node research/disaster/verify_phase5.js`（架空条件。詳細は再現手順）。
