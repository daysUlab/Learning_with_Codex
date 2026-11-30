# Learning with Codex 教科書プロジェクト

このリポジトリは、複数分野を横断する教科書プロジェクトです。
各タワーはスケルトンから始め、`PROGRESS.md` のキューに沿って本文・演習・図解を段階的に整備します。

`logic_tower` は本線と発展・応用68記事を本文化済みです。ほかのタワーの状態は各 `PROGRESS.md` を正本として確認します。

`physics_tower` の電磁気学章は、Maxwell方程式から回路、半導体デバイス、DRAM・NAND・HBM・GPU・SSD、AI計算基盤への入口まで本文化済みです。
解析力学・熱力学・統計力学も、Newton力学から巨視的状態量、微視的確率、量子統計へ進む一続きの本線として本文化済みです。
量子力学章は、古典像が破綻する実験から状態・演算子・測定・時間発展を組み立て、解析力学・量子統計・半導体の伏線を回収し、原子・分子・固体・量子情報・場への境界まで本文化済みです。

## 公開教科書ライブラリ

[教科書一覧（HTML・PDF）](https://daysulab.github.io/Learning_with_Codex/)

## トップレベル目次
- [logic_tower](logic_tower/README.md)
- [math_tower](math_tower/README.md)
- [physics_tower](physics_tower/README.md)
- [db_tower](db_tower/README.md)

## 進め方
- 基本は overview から読み始めます。
- 各章は基礎ノートを順に追加します。
- 演習や補足は `templates/` のテンプレートを利用します。
- 進捗管理は `*/PROGRESS.md` と `PROGRESS.md` を併用して確認します。

## 教材制作の手順
- [教科書制作の進め方](TEXTBOOK_WORKFLOW.md)：新規設計・章の執筆・根拠・図版・レビュー・完了チェックリスト
- [CI・ビルド・公開運用](TEXTBOOK_PUBLICATION.md)：HTML/PDF生成、差分ビルド、ポータル、新教材登録、障害対応と実績
- [共通仕様](SPEC.md)・[エージェント作業規則](AGENTS.md)：作業開始時に参照

## Quarto版教科書
- [集合論から学ぶデータベース理論](db_tower/05_database_theory/README.md)（全24章計画・第1〜5章初稿）

- [高校数学から学ぶ場の量子論](physics_tower/12_quantum_field_theory/README.md)（HTML・PDF生成対応、初稿版）

- [高校数学から学ぶ数理論理学と超準解析](logic_tower/06_logic_and_analysis/README.md)（全18章初稿）

- [数式なしでわかる宇宙のロマン／高校数学から解き明かす宇宙物理学](physics_tower/astrophysics_and_cosmology/README.md)（二巻構成、前編全26章・一次レビュー済み、後編の進捗は教材側で管理）

- [なぜ宇宙には物質が存在するのか：ニュートリノの発見から逆向きに学ぶ現代物理学](physics_tower/neutrino_and_matter_origin/README.md)（独立教材、全12章初稿・用語集・数式索引）

- [日常の意思決定と行動最適化](math_tower/everyday_decision_optimization/README.md)（全18章設計、第1〜12章初稿・自己一次レビュー済み・公開未登録）
