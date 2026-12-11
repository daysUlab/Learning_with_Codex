# 研究事例の候補台帳（2026-12-10）

設計段階の資料。検索結果・公開概要の確認を起点とする。以下は採用候補であり、全文精査、コード再実行、独立検証を完了した意味ではない。執筆時には一次資料の本文、原コードの版、第三者の検証記録、問題文の一致、学術的な受容を別々に調査する。

| 事例 | 発表・時期 | 起点資料 | 分類と残課題 |
|---|---|---|---|
| AlphaProof Nexus | 2026-05-21 | https://arxiv.org/abs/2605.22763 | 研究問題の探索。解決数・問題の出自・新規性・探索費用は原論文で確認 |
| フェルマーの最終定理の形式化 | 2026-09-04 | https://www.anthropic.com/research/formalizing-fermats-last-theorem | 既存定理の形式化。発表者の報告と独立確認を区別し、公理・コード・規模・期間を調査 |
| リーマン予想・Dirichlet L関数の一般化リーマン予想をめぐる発表 | 2026-11-20 | https://apnews.com/article/4fe8b69a891f160f9e7f0c85af8c55c8 ; https://arxiv.org/abs/2612.08225 | 発表と検証・学術評価の事例。原発表・共同声明・複数チェッカー・命題の一致・人間可読化・学界の評価を追跡。ここでは解決確定を断言しない |
| Leanの普及・産業利用 | 2026年 | https://lean-lang.org/fro/about/ ; https://lean-lang.org/ | FRO公式の時系列から個別の一次発表に遡る。SymCrypt等の対象範囲を調査 |
| 球充填、有限単純群分類等 | 2026年の候補 | https://lean-lang.org/fro/about/ | 個別の原資料を確認するまで具体的な成果・日付・数値は保留 |
| 2024 IMO、DeepSeek-Prover、Aristotle、LeanDojo | 2024–2026 | 個別原論文・公式発表は執筆時取得 | 競技成績、ベンチマーク、研究成果を混同しない |

各項目の詳細台帳には確認日、公開・改訂日、取得範囲、原文の主張、証明対象、使用版、公理・検証の範囲、独立検証、未確認事項、教材での説明範囲、出典を記録する。著作権・図版利用条件を確認し、説明は独自に書く。

公式教材の参照候補： https://lean-lang.org/theorem_proving_in_lean4/ 、https://leanprover-community.github.io/mathematics_in_lean/ 、https://lean-lang.org/functional_programming_in_lean/ 、https://lean-lang.org/doc/reference/latest/ 。参照範囲は実際に読んだ際に記録する。

## 採用時確認台帳（2026-12-11 JST）

下記は第44・45章の初稿根拠。検索概要と本文取得を区別する。論文・資料の全件の証明コードの再実行は本書では未実施。

| 事例 | 一次資料と日付 | 実際に確認した範囲 | 採用する主張・保留 |
|---|---|---|---|
| GPT-f | https://arxiv.org/abs/2009.03393 (2020) | 要旨 | Metamathでの言語モデルによる証明探索。実験再現なし |
| LeanDojo | https://arxiv.org/abs/2306.15626 (2023); https://arxiv.org/abs/2611.09048 (2026-11) | 要旨・検索概要 | 補題検索・環境、v2の統合。評価再現なし |
| AlphaProof | https://pmc.ncbi.nlm.nih.gov/articles/PMC12999475/ (2025論文、IMOは2024) | 検索概要と表の報告 | AlphaProof 3問、AlphaGeometry 2 1問、合計28点。競技時間等の条件差を明示 |
| DeepSeek-Prover-V2 | https://arxiv.org/abs/2504.21801 (2025-04) | 要旨 | 671Bの著者報告88.9%、49/658。比較条件を保留 |
| Aristotle | https://arxiv.org/abs/2510.01346 (2025-10) | 要旨 | 2025 IMO金相当の著者報告。試行・評価条件の精査は残る |
| Nexus | https://arxiv.org/abs/2605.22763 (2026-05-21) | 要旨、本文§1–3・設計・実験・付録の抜粋 | 9/353、44/492の著者報告、命題の固定・検査の仕組み。公開コード https://github.com/google-deepmind/alphaproof-nexus-results は未再実行、新規性独立確認なし |
| 8次元球充填 | https://thefundamentaltheor3m.github.io/Sphere-Packing-Lean/ (2026-02-23告知); https://arxiv.org/abs/2604.23468 | 告知の検索概要、論文要旨 | 2016年の解の形式化、Gauss支援。既存定理、独立実行なし |
| Fermat | https://www.anthropic.com/research/formalizing-fermats-last-theorem (2026-09-04) | 公式検索概要、本文openは取得不能 | 形式化の発表。時間・規模・公理の細部は保留。独立検証なし |
| Riemann | https://lean-lang.org/fro/about/ (2026-11-20発表の公式年表); https://www.claymath.org/news/ (2026-12-04声明) | 公式検索概要。CMIニュース本文openは古い2026-07版を返した | 形式検証された証明の発表、CMI声明。独立検証報告の全原文・コード・正式認定は未確認。短縮版の報告は紹介にとどめる |
| SymCrypt | https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/ (2026-07-13) | 公式検索概要 | Rust・Aeneas・Leanによる暗号処理の検証。製品全体の安全保証とはしない |
| その他候補 | 有限単純群分類等 | 個別一次資料の精査なし | 初稿で具体的成果・数値を断定しない |

2026年の主張は時点付きで更新対象とする。公開前の残課題：原コード・コミット、公理監査、独立検査報告、論文改訂・査読、発表者の主張と第三者の新規性評価の照合。図は独自模式図のみ。


## 2026-12-11 再確認

- NexusのarXiv v2（2026-06-08改訂）の要旨と版履歴を取得。著者報告9/353・44/492を再確認。
- 球充填プロジェクト公式ページ本文を取得。2月23日の到達点は穴のない形式証明であり、同ページは保守性改善・再編・レビューが必要と明記している。証明の受理と上流への統合を区別する。
- CMI声明の直接URL https://www.claymath.org/news/millennium-prize-problems-update/ を特定（2026-12-04）。検索概要を確認したが本文取得は失敗。Anthropic発表も本文取得失敗。数字の追加断定は行わない。
- Lean 4開発開始2018年・4.0正式公開2023-09-08は公式リファレンス・リリース情報の検索概要で確認。
