# なぜ宇宙には物質が存在するのか
ニュートリノの発見から逆向きに学ぶ現代物理学。高校数学III・C（行列・量子力学は未習）を出発点にする独立Quarto Book。旧QFT教材は保持する。

- [編集設計・全体プロット](DESIGN.md)
- [はじめに](index.qmd) / [第1章](chapters/01_discoveries.qmd) / [第2章](chapters/02_standard_model.qmd) / [第3章](chapters/03_oscillation.qmd) / [第4章](chapters/04_neutrino_mass.qmd) / [第5章](chapters/05_leptogenesis.qmd)
- [根拠と参照範囲](references.qmd) / [進捗](PROGRESS.md) / [レビュー](REVIEW.md)

```sh
cd physics_tower/neutrino_and_matter_origin
python3 scripts/check.py
quarto render
```

Quarto 1.7.34、日本語LuaLaTeX、Noto CJKフォント、SVG変換用rsvg-convertが必要。専用CIはHTML/PDFを生成し、Actionsの neutrino-matter-book 成果物へ保存する。共通Pagesへの組み込みは独立CI成功後の別工程とする。生成物はコミットしない。

今後も `neutrino-matter-book` 専用ブランチで作業する（2026-11-29ユーザー決定）。
