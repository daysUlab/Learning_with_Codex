# 数学はコンピュータで証明できるのか

高校数学から数理論理学・型理論・Lean・AIによる数学研究へ。高校生向け、プログラミング・大学数学・形式論理未習を想定した独立Quarto教材。

第1版は2026年12月11日に公開済み。全48章353節、PDF282ページ、演習144問・解答、付録A〜O、用語集・数式索引・参考資料を収録。

- [HTML版](https://daysulab.github.io/Learning_with_Codex/lean-formal-mathematics/)
- [PDF版](https://daysulab.github.io/Learning_with_Codex/lean-formal-mathematics/lean-formal-mathematics.pdf)
- [公開CI](https://github.com/daysUlab/Learning_with_Codex/actions/runs/48694825146)

ローカルで教材ディレクトリから `python3 scripts/check.py` と `bash scripts/check_lean.sh` を実行します（後者はElanと固定版Leanが必要）。Quartoと日本語LuaLaTeXを用意した場合は `quarto render` で生成します。通常の執筆pushでは全量ビルドしません。

- [設計と全48章目次](DESIGN.md)
- [制作進捗](PROGRESS.md)
- [レビュー記録](REVIEW.md)
- [研究事例の候補と調査方針](research/CASE_STUDIES.md)

既存の[数理論理学・超準解析](../06_logic_and_analysis/README.md)とは独立し、関連概念は必要時に相互参照します。共通の[制作手順](../../TEXTBOOK_WORKFLOW.md)・[文章品質ガイド](../../TEXTBOOK_WRITING_GUIDE.md)に従います。


第31章以降はMathlib v4.33.0（固定コミットdb584cd6d46c92f209a44c0f1c829460d327499d）を用いる。教材ディレクトリで `lake exe cache get`、`lake env lean lean/MathlibExamples.lean`。前半の `lean lean/Examples.lean` は標準Leanのみで引き続き検査する。


2026-12-11：全48章の標準Lean・Mathlib検査成功を確認、公理依存を全固定。付録・索引追加。第2回候補の生成・目視確認、main統合、Pages公開、公開CIからのHTTP取得を確認済み。
