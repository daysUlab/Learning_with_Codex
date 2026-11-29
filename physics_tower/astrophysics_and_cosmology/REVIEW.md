# 前編・後編の品質レビュー

初稿、一次レビュー、CI、目視、公開を独立して管理する。前編は3章単位（最終回は2章）で進める。

## 2026-11-29 前編第1〜3章

- CI #26（46235110234）：公式39点、自作161点、HTML図版参照200点、PDF310ページの画像化、エラー0。目視未実施。独立レビュー用ZIP取得後、実行環境のClientErrorで展開不可。
- 第1章：地球直径1 cm模型の月・太陽の中心間距離（約30.3 cm、約118 m）を検算。プロキシマまで約270 kmの縮尺も整合。Hubbleの約2億恒星は画像で識別された数であり全恒星数ではない。宇宙年齢と距離の区別を補足。図版2点、演習4問。
- 第2章：年周視差の1 AU基準と最大2倍の位置差、距離指標の較正、光度と見かけの明るさ、地平線の区別を確認。Gaiaの2025-01-15観測終了を明記、逆二乗則の具体例追加。MoM-z14の14.44、約2.8億年、光の伝播約135億年をNASA公式2026-01-28資料と照合。図版6点（自作5、公式1）、演習5問。
- 第3章：渦巻腕の構造と恒星の運動を区別。Sawala et al. (2025)の100億年以内に合体しない確率約50%とモデルの理想化を確認。ESOの150時間、300万光年のフィラメントと整合。図版7点（自作2、公式5）、演習6問。
- 3章の末尾、図版の種類、資料確認範囲を修正。演習と解答の対応を本文で確認。全図の科学的妥当性・実際の画像表示・全原著の再精査は未完了。今回の修正後のCIも未確認。

### 再照合資料

- [ESA/Hubble, Andromeda mosaic](https://esahubble.org/images/heic2501a/)
- [ESA, Gaia factsheet](https://www.esa.int/Science_Exploration/Space_Science/Gaia/Gaia_factsheet)
- [NASA, MoM-z14](https://science.nasa.gov/missions/webb/nasa-webb-pushes-boundaries-of-observable-universe-closer-to-big-bang/)
- [Sawala et al., Nature Astronomy](https://doi.org/10.1038/s41550-025-02563-1)
- [ESO, cosmic filament](https://www.eso.org/public/images/potw2504a/)

次回：第4〜6章の一次レビュー、前編PDF目視の再試行。

## 2026-11-29 前編第4〜6章

- 第1〜3章の修正版CI #29（46236862901）成功。
- 第4章：NASAの太陽中心温度約1500万℃・光球約5500℃、ESA/Webb L1527約460光年を照合。温度単位を明記し、水素融合の質量欠損約0.7%とニュートリノによるエネルギー輸送、有効温度の定義、SNOの電子成分と全活動的成分の測定の違いを補足。公式2図・自作4図・演習5問。
- 第5章：OpenStaxの0.4太陽質量の主系列寿命約2000億年、1太陽質量約100億年、ESA/Webbのリング星雲約2500光年を確認。地球と同じ体積・0.6太陽質量という仮定で平均密度は約1.1×10^6 g/cm³、地球の約20万倍と検算。パウリの排他原理と縮退圧の説明を補足。核崩壊型とIa型の機構、初期質量だけでは残骸が決まらないことを確認。公式2図・自作4図・演習6問。
- 第6章：原始水素・ヘリウムの質量比75:25と個数比約92:8（微量成分無視）の区別を追加。ベータマイナス崩壊の生成粒子、GW170817のストロンチウムと金の直接検出を区別。GRB 230307Aの2.15 μm放射のテルル解釈を具体化し、2026年論文の塵モデルを仮定した条件付きの反論と区別。公式2図・自作4図・演習6問。
- 3章の図版参照18点と演習・解答の対応を原稿で確認。画像の表示品質、すべての図の視覚的正確性、原著全文・観測データの再解析は未実施。今回修正後のCIは未確認。

### 再照合資料

- [NASA Sun Facts](https://science.nasa.gov/sun/facts/)
- [ESA/Webb L1527](https://esawebb.org/images/weic2219a/)
- [Nobel Prize in Physics 2015](https://www.nobelprize.org/prizes/physics/2015/press-release/)
- [OpenStax Astronomy 2e 22.1](https://openstax.org/books/astronomy-2e/pages/22-1-evolution-from-the-main-sequence-to-red-giants)
- [ESA/Webb Ring Nebula](https://esawebb.org/images/weic2320b/)
- [NASA Type Ia Supernovae](https://science.nasa.gov/mission/roman-space-telescope/type-ia-supernovae/)
- [ESO 初期元素合成](https://supernova.eso.org/exhibition/1104/?lang=en)
- [ESO GW170817ストロンチウム](https://www.eso.org/public/news/eso1917/)
- [Levan et al.](https://www.nature.com/articles/s41586-023-06759-1)（本文該当箇所）
- [Arunachalam et al.](https://academic.oup.com/mnras/article/550/2/stag1158/8735174)（検索取得範囲・公開要旨。本文再取得は失敗）

次回：第7〜9章の一次レビュー、最新CI確認、PDF目視。
