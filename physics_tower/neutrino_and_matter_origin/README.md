# なぜ宇宙には物質が存在するのか
ニュートリノの発見から逆向きに学ぶ現代物理学。高校数学III・C（行列・量子力学は未習）を出発点にする独立Quarto Book。旧QFT教材は保持する。

- [編集設計・全体プロット](DESIGN.md)
- [はじめに](index.qmd) / [第1章](chapters/01_discoveries.qmd) / [第2章](chapters/02_standard_model.qmd) / [第3章](chapters/03_oscillation.qmd) / [第4章](chapters/04_neutrino_mass.qmd) / [第5章](chapters/05_leptogenesis.qmd) / [第6章](chapters/06_decay_width.qmd) / [第7章](chapters/07_cp_asymmetry.qmd) / [第8章](chapters/08_quantum_fields.qmd) / [第9章](chapters/09_principles.qmd) / [第10章](chapters/10_reconstruction.qmd) / [第11章](chapters/11_boltzmann.qmd) / [第12章](chapters/12_testability.qmd)
- [用語集](glossary.qmd) / [数式索引](formula_index.qmd)
- [根拠と参照範囲](references.qmd) / [進捗](PROGRESS.md) / [レビュー](REVIEW.md)

```sh
cd physics_tower/neutrino_and_matter_origin
python3 -m pip install -r requirements.txt
python3 scripts/leptogenesis.py --output figures
python3 scripts/check.py
quarto render
```

Quarto 1.7.34、日本語LuaLaTeX、Noto CJKフォント、SVG変換用rsvg-convertが必要。専用CIはHTML/PDFを生成し、Actionsの neutrino-matter-book 成果物へ保存する。共通Pagesの公開工程に組み込む設定を追加。[HTML版](https://daysulab.github.io/Learning_with_Codex/neutrino/)・[PDF版](https://daysulab.github.io/Learning_with_Codex/neutrino/neutrino-matter.pdf)。第3〜9章改稿を含む全12章版の公開CI成功済み。専用CIは独立維持する。生成物はコミットしない。

今後も `neutrino-matter-book` 専用ブランチで作業する（2026-11-29ユーザー決定）。

第11章のSVG・CSV・JSONはスクリプトから生成する（生成物をコミットしない方針）。HTMLの公開成果物には数値データを含める。

全12章の初稿完成。最新CI成功・公開更新、全体の読者レビューとPDF目視を完了した段階で完成版とする。
