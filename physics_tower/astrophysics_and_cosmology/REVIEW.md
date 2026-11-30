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

## 2026-11-29 前編第7〜9章

- 第4〜6章修正版CI #32（46239594004）成功。
- 第7章：NASAの2025年9月確認済み6000個到達と51 Pegasi bの4.2日を照合。地球・太陽の半径比から減光約84 ppm、等方的な観測方向を仮定した円軌道のトランジット確率約0.47%を検算し、選択効果と視線速度の傾斜角依存を補強。公式2図・自作4図・演習6問。
- 第8章：熱収支とハビタブルゾーンの両境界の物理的意味を補足。Kopparapuらの0.99・1.70 AU、TRAPPIST-1 eの公式透過分光の説明を照合。K2-18 bの生命指標について候補モデル間の比較と分子同定の区別、さらに非生物的生成経路を排除する必要性を明確化。Nature AstronomyおよびA&Aの公開検索取得範囲で確認（後者の本文再取得はCache miss）。公式2図・自作6図・演習6問。
- 第9章：1.4太陽質量・半径12 kmの平均密度約3.85×10^17 kg/m³、小さじ5 mL相当約19億トン、ニュートン表面重力約1300億g、シュワルツシルト半径約4.13 kmを検算。NICERの2024年2解析の中央値・68%信用区間、電波観測由来の質量事前情報を照合。J0952−0607の2022年2.35±0.17から2026年2.35±0.11太陽質量への統計的不確かさ約35%縮小を明示。公式3図・自作5図・演習6問。欠落図の正式ビルド合格基準を現行CIに合わせた。
- 3章の図版参照22点と演習18問・解答の対応を原稿で確認。PDF目視、全図の視覚的正確性、原著全文の精査、独立分光・状態方程式推定は未実施。修正後CIは未確認。

### 再照合資料

- [NASA, 30 Years of Exoplanets](https://science.nasa.gov/exoplanets/30-years-of-exoplanets-compilation/)
- [NASA, How We Find and Characterize](https://science.nasa.gov/exoplanets/how-we-find-and-characterize/)
- [Kopparapu et al. 2013](https://doi.org/10.1088/0004-637X/765/2/131)（公開書誌）
- [ESA/Webb TRAPPIST-1 e](https://esawebb.org/images/trappist1e/)
- [Challenges in the detection of gases in exoplanet atmospheres](https://www.nature.com/articles/s41550-025-02730-4)
- [K2-18 b atmospheric composition (2026)](https://doi.org/10.1051/0004-6361/202557718)（検索取得範囲）
- [NICER J0437−4715](https://scholars.unh.edu/faculty_pubs/2402/)、[J0740+6620](https://doi.org/10.3847/1538-4357/ad5f1f)
- [Romani et al. 2022](https://doi.org/10.3847/2041-8213/ac8007)、[2026](https://arxiv.org/abs/2512.05099)

次回：第10〜12章の一次レビュー、最新CI確認、PDF目視。

## 2026-11-29 前編第10〜12章

- 第7〜9章修正版CI #34（46240191115）は着手時・確認時とも実行中。成功は未確認。
- 第10章：Hesselsらの716 Hz、1.39665 ms、仮定半径12 kmの赤道速度0.1801cを確認・検算。NANOGrav 2023年の67天体のタイミング残差の角距離依存相関を明確化。磁場のモデル依存推定を補足。GECAMの2022-10-14と2022-11-20のFRB関連X線バーストの2026年論文を反映（後者は検索取得範囲のみ、本文再取得失敗）。公式1図・自作6図、演習6問。
- 第11章：非回転解の影の直径比3√3/2 ≈2.598を検算。画像面の捕獲境界と面積半径、光子リングと光子球を区別。NASA SVSの光路・ビーミング説明を公式本文で再確認。明るい側は観測方向・回転方向に依存することを追記し、欠落時のCI基準とキャプションを整合。公式5図・自作6図、演習6問。
- 第12章：静止時計4条件の秒換算3415.26、2545.58、1085.44、358.21を検算。2 mの間隔に対する地平面での潮汐加速度は10太陽質量で2.061×10^8 m/s²、400万太陽質量で1.288×10^-3 m/s²。質量の逆二乗依存を追記。面積半径と固有距離、ISCOの限界安定性、エルゴ領域と脱出不能領域を区別。自作8図、演習6問。
- 3章の図版参照26点を確認。修正後CI、PDF目視、図版自体の視覚的妥当性、すべての観測原著全文の再精査は未完了。光線追跡・観測データの独立再解析は未実施。

### 再照合資料

- [Hessels et al. 716 Hz](https://arxiv.org/abs/astro-ph/0601337)
- [NANOGrav 15 yr data](https://arxiv.org/abs/2306.16213)
- [GECAM MXB 221014](https://academic.oup.com/mnras/article/546/4/stag312/8489504)（公開要旨・検索取得範囲）
- [GECAM MXB 221120](https://doi.org/10.1051/0004-6361/202658841)（検索取得範囲）
- [NASA SVS 13326](https://svs.gsfc.nasa.gov/13326/)（公式本文）
- [Einstein Online: Changing places](https://www.einstein-online.info/en/spotlight/changing_places/)
- [Constraining spacetime metrics within and outside general relativity through the Galactic Center black hole shadow](https://doi.org/10.1140/epjc/s10052-023-11226-2)（捕獲半径の記述）

次回：第13〜15章の一次レビュー、CI確認、PDF目視。

## 2026-11-29 前編第13〜15章

- 第7〜9章修正版CI #34（46240191115）、第10〜12章修正版CI #36（46240551180）とも成功。
- 第13章：非回転ブラックホールの薄い円盤の標準モデル（ISCOでのトルクなし）で効率5.719%、1 kgあたり約5.14×10^15 Jを検算。J0529−4351の約170億太陽質量、500兆太陽光度超、1太陽質量/日の降着を2024年の原著要旨・ESO発表と照合。降着率とブラックホールの質量増加率を区別。視線角30度・速度0.9cで見かけの横速度約2.04cの例とGRBのT90の定義を追加。AT2024tvdはNASA公式発表を照合。公式1図・自作5図、演習6問。
- 第14章：等速運動する二慣性系の時間遅れの相互性と遠隔同時性を補足。速度6条件の固有時（9.9499、8.6603、6、4.3589、1.4107、0.4471年）を再計算。双子の例では地球10年・宇宙船6年、折り返しの同時刻割当は地球時刻1.8→8.2年（実際の時計の跳躍ではない）。ミューオン659.54 m、GPSの38 μsを光伝播距離に換算すると11.39 km。Einstein OnlineとNISTの公開解説に照合。自作6図、演習6問。
- 第15章：加速座標系と時空曲率の区別、重力レンズによる表面輝度保存（吸収なし・定常レンズ・幾何光学）、CassiniのPPN gammaの定義と符号を補足。水星の近日点移動42.981秒角/世紀、地上1 mの時計差9.431 ps/日、太陽縁の偏向1.7513秒角を検算。NISTの2022年実験とCassini 2003年原著要旨（gamma=1+(2.1±2.3)×10^-5）、ESA/Webbのレンズ画像説明を照合。公式2図・自作6図、演習6問。
- 合計20図の原稿参照、18問の演習・解答を確認。新規画像転載なし。修正後のCI、PDF目視、全図の視覚的妥当性、原著全文の全面再精査は未完了。観測データの独立再解析は行っていない。

### 再照合資料

- [Wolf et al. 2024](https://www.nature.com/articles/s41550-024-02195-x)、[ESO J0529−4351](https://www.eso.org/public/news/eso2402/)
- [NASA AT2024tvd](https://science.nasa.gov/missions/hubble/nasas-hubble-pinpoints-roaming-massive-black-hole/)
- [Einstein Online 光時計](https://www.einstein-online.info/en/spotlight/light-clocks-time-dilation/)、[双子](https://www.einstein-online.info/en/spotlight/twins/)
- [NIST GPS・原子時計](https://www.nist.gov/atomic-clocks/a-powerful-tool-for-science/putting-einstein-test)、[JILA 2022](https://www.nist.gov/news-events/news/2022/02/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale)
- [Bertotti et al. 2003](https://doi.org/10.1038/nature01997)
- [ESA/Webb RX J1131](https://esawebb.org/images/potm2406a/)、[SMACS](https://esawebb.org/images/potm2503a/)

次回：第16〜18章の一次レビュー、最新CI確認、PDF目視。

## 2026-11-29 前編第16〜18章

- 第13〜15章修正版CI #38（46242778991）成功。PR #146はmain側の別教材の更新に伴う分岐がありmergeable=false。既存のmain差分は上書きせず、統合時に競合確認を行う。
- 第16章：GW150914の代表ストレイン10のマイナス21乗、4 kmの差動長4アトメートル、3太陽質量相当5.36×10^47 Jを検算。非球対称性だけでは放射条件として不十分なため四重極の時間変化を補足。GW250114の2025年LVK論文と2026-06-24公開Nature論文の要旨・プレプリント概要を確認し、地平面の回転・表面重力のモデル依存の特徴を説明。公式2図・自作7図・6問。
- 第17章：Hawking 1976年の公開概要とWaldのレビューを照合。太陽質量温度61.70 nK、地球質量0.02054 K、400万太陽質量15.42 fK、単純蒸発寿命2.10×10^67年、エントロピー1.049×10^77（ボルツマン定数単位）を検算。表面重力の意味と熱的放射・全体の量子相関を区別。自作6図・6問。アイランド関連文献の全文再取得は403、Scholarpediaはタイムアウト。
- 第18章：Planck 2018最終解析公開要旨（H0=67.4±0.5、物質割合0.315±0.007）とCERN反物質公式解説を再照合。H0=70のハッブル時間139.68億年、光速相当の後退距離約139.68億光年を検算。粒子地平線との区別、物質・反物質の例を補足。自作8図・6問。
- 文体：DESIGN.mdに「宇宙のロマンが伝わる文章」を追加。各章2箇所、計6箇所に自然な感嘆符を追加した。理論上の予測は直近で明示する。既レビュー第1〜15章の文体反映は公開前の別パス。
- 合計23図の原稿参照、18問の演習と解答を確認。図自体の視覚的品質、PDF目視、修正後CI、全原著全文、独立データ解析は未確認。

### 再照合資料

- [LIGO GW150914](https://ligo.org/science-summaries/gw150914/)、[GWOSC](https://gwosc.org/events/GW150914/)
- [LVK GW250114 2025](https://dcc.ligo.org/LIGO-P2500421/public)、[Nature 2026](https://www.nature.com/articles/s41586-026-10696-0)、[プレプリント](https://arxiv.org/abs/2510.01001)
- [Hawking 1976](https://doi.org/10.1103/PhysRevD.13.191)、[Wald 2001](https://doi.org/10.12942/LRR-2001-6)
- [Planck 2018](https://arxiv.org/abs/1807.06209)、[CERN Antimatter](https://home.cern/science/physics/antimatter/)

次回：第19〜21章一次レビュー、最新CI、main競合確認、公開前の文体パス・PDF目視。

## 2026-11-29 文体方針の見直し

- ユーザーの指示により、感嘆符を意図的に追加する方針を撤回。第16〜18章に追加した6箇所を従来の自然な説明文に戻した。物理的補強・検算・出典は維持し、重複した強調文は削除。
- DESIGN.mdを更新。第1〜15章への感嘆符の追加パスも取りやめる。
- 文体修正前のCI #42（46248416214）は成功。今回の修正後CIとPDF目視は未確認。

## 2026-11-29 前編第19〜21章

- 第16〜18章の文体修正版CI #45（46248985659）成功。従来の自然な文体を維持。
- 第19章：Planck 2018 X のスカラー指数0.9649±0.0042（68% CL）、BICEP/Keck 2021のr上限0.036（95%）を公開資料で照合。60 e-foldは1.142×10^26倍、3000 K/2.725 K=1100.9、典型的温度差27.25 μKを再計算。ハッブル半径を各時点の膨張率で定義し、粒子地平線との差、音響地平線の見かけ角度とピーク、通常物質による圧縮・膨張ピークの差を補足。IPACの正距円筒投影を公式本文で確認。公式2図・自作7図・6問。
- 第20章：Hebeの2026年3月プレプリントの観測箇所・代替解釈を確認。GN-z11近傍のHeII 164.0 nm輝線確認と金属輝線の非検出を区別し、初代星の確定ではないことを明示。JADES-GS-z13-1の2025年原著にライマンα赤方偏移13.05±0.01を確認、121.6 nm×14.05=1708.48 nmを検算。21 cm線の4条件を再計算（202.86、129.09、67.62、45.81 MHz）。HERA Phase IIの2026年2月10日刊行、2週間の観測、8帯域、赤方偏移5.6〜24.4、2σ上限を公開要旨・序論で確認。全天平均信号と空間ゆらぎの違いを追記。公式2図・自作7図・6問。
- 第21章：球対称で200 km/sの平坦な回転曲線を仮定し、10/20/40 kpcの内包質量約930/1860/3720億太陽質量を再計算。密度の逆二乗依存が近似の成立範囲だけに対応することを補足。物質中のダークマター割合は26.5/(26.5+4.9)=84.4%。NASAの2025年弾丸銀河団の公式説明を照合。LZ共同研究arXiv:2609.02823の要旨・解析・結果の取得箇所で、2.84トン年、248±23(stat)±23(sys) keVの1候補事象、最大局所有意性3.4σ、探索効果補正後2.6σ、非ブラインド解析を確認。背景のみの仮説下のp値とダークマター仮説の確率を明確に区別。公式2図・自作8図・6問。
- 合計28図の原稿参照、18問の演習・解答を確認。既存の公式図版欠落時の文章を現在の必須取得CIに合わせた。修正後CI・PDF目視、全原著の全文再精査、観測データと統計解析の独立再現は未実施。LZ公式発表本文の再取得はCache missのため検索取得部分と原著プレプリントで照合。

### 再照合資料

- [Planck 2018 X](https://doi.org/10.1051/0004-6361/201833887)、[IPAC全天図](https://planck.ipac.caltech.edu/image/planck13-002a)、[BICEP/Keck](https://arxiv.org/abs/2110.00483)
- [Hebe](https://arxiv.org/abs/2603.20362)、[JADES-GS-z13-1](https://doi.org/10.1038/s41586-025-08779-5)、[HERA Phase II](https://arxiv.org/abs/2511.21289)
- [NASA Bullet Cluster](https://science.nasa.gov/missions/webb/nasa-webb-pierces-bullet-cluster-refines-its-mass/)、[LZ 2026](https://arxiv.org/abs/2609.02823)

次回：第22〜24章一次レビュー、最新CI、PDF目視。

## 2026-11-29 前編第22〜24章

- 第19〜21章修正版CI #47（46250320763）：CI #47成功。
- 第22章：平坦な物質・宇宙定数モデルの密度等価尺度0.77186、加速開始尺度0.61263（z=0.6323、約61.02億年前）、H0差の独立正規誤差による単純比較4.89σを検算。ハッブルパラメータと現在値、BAOのドラッグ時代とCMB最後の散乱の音響地平線を区別。DES-Dovekie本文・表11でΔχ²=-13.5、3.2σ、ベイズ比較約5:1（弱い支持）を確認。DESI Lyα DR2 IVの2026-08-04改訂要旨（2.7σ/3.2σ）を追記。自作10図・6問。
- 第23章：宇宙定数支配極限で倍増時間121.50億年、一定ファントムモデルの発散まで1168.56/584.28/233.71億年を検算。加速と事象地平線の成立条件、収縮とクランチ、陽子部分寿命と崩壊時刻を区別。Super-Kの2026-10-26論文の別崩壊経路の90% CL下限7.2×10^33/4.5×10^33年を追記。CERN Courierの2026年公開解説を照合。自作9図・6問。
- 第24章：ワームホールの経路長と時計の条件、静的球対称の喉のヌルエネルギー条件、プランク長1.616×10^-35 mを確認。2022年量子実験への2025年Natureの批判と原著者の反論を両方追加。重力によるもつれについて2025年Natureの主張と2026年Classical and Quantum Gravityの反論の公開取得箇所を照合し、媒介・局所性・物質の記述の仮定を明示。自作9図・6問。
- 28図の原稿参照、18問の演習と解答を確認。新規外部画像なし。修正後CI、PDF目視、全論文全文の精査、観測や数値実験の独立再解析は未完了。

### 再照合資料

- [DES-Dovekie](https://doi.org/10.1093/mnras/stag632)（本文・表11）、[DESI DR2 IV](https://arxiv.org/abs/2607.27410)（v3要旨）、[公式発表](https://www.desi.lbl.gov/2026/07/30/new-desi-dr2-lyman-alpha-results-shed-light-on-dark-energy/)
- [Super-K 2020](https://doi.org/10.1103/PhysRevD.102.112011)、[Super-K 2026](https://doi.org/10.1103/frxr-pk3t)（公開要旨）、[CERN Courier](https://cerncourier.com/a/what-can-you-do-with-380-million-higgs-bosons/)
- [Kobrin et al.](https://doi.org/10.1038/s41586-025-08939-7)、[Jafferis et al. reply](https://doi.org/10.1038/s41586-025-08995-z)、[古典重力ともつれ 2025](https://doi.org/10.1038/s41586-025-09595-7)、[反論 2026](https://doi.org/10.1088/1361-6382/ae6f62)

次回：第25〜26章一次レビュー、最新CI確認、PDF目視とmain統合前点検。

## 2026-11-29 前編第25〜26章

- 第22〜24章修正版CI #50（46250883286）成功。
- 第25章：NASAの6000惑星到達時期（2025年9月）、Wrightらの8次元探索枠組み、BLC1の約982 MHz・類似干渉信号、3I/ATLASの観測条件付き非検出、SETI@homeの約120億→約100万→約100件の選別を確認。ドレイク方程式の定常的期待値と実際の検出数を区別。銀河横断1000万年、通信往復200年、期待値1/100/10000を検算。自作10図・6問。
- 第26章：レイリー基準の0.12582/0.012582秒角、ALMAの波長/基線長0.01289秒角、EHTの26.81マイクロ秒角を検算。干渉計と開口の解像度の定義の違い、ALMAの短基線補完、IceCubeのNGC 1068信号79(-20,+22)個・4.2σを原著要旨と照合。推定事象数と粒子個別の帰属を区別。公式2図・自作8図・6問。
- 前編全26章の一次内容レビュー完了。今回20図の原稿参照、12問の演習・解答を確認。修正後CI、PDF全ページ目視、全原著の全文精査、公開確認、前後編対応の最終点検は未完了。観測データの独立再解析なし。

### 再照合資料

- [NASA 30 years of exoplanets](https://science.nasa.gov/exoplanets/30-years-of-exoplanets-compilation/)、[Wright 2018](https://arxiv.org/abs/1809.07252)
- [Smith 2021](https://doi.org/10.1038/s41550-021-01479-w)、[Sheikh 2021](https://doi.org/10.1038/s41550-021-01508-8)、[3I/ATLAS](https://seti.berkeley.edu/atlas/overview.html)、[SETI@home 2026](https://news.berkeley.edu/2026/01/12/for-21-years-enthusiasts-used-their-home-computers-to-search-for-et-uc-berkeley-scientists-are-homing-in-on-100-signals-they-found/)
- [ALMA Basics](https://almascience.eso.org/about-alma/alma-basics)、[Crab](https://esahubble.org/images/potw1720a/)、[ALMA array](https://www.eso.org/public/images/eso1312a/)、[IceCube NGC 1068](https://arxiv.org/abs/2211.09972)

次回：全26章の修正版CI、PDF目視と図版200点・参考文献リンク・前後編対応の最終点検、PR統合と公開検証。

### 旧CI成果物の優先4ページ目視（2026-11-29）
CI #26（46235110234、一次レビュー前）の検査ZIP内の150 dpi画像4ページを実際に表示して確認。p.103 図9.7（J0030の表面モデル）、p.128 図11.8（降着円盤の光路）、p.132 図11.10（NASA視点1）、p.133 図11.11（NASA視点2）はいずれも実画像と日本語キャプション・クレジットが掲載され、欠落表示や重大なクリッピングは認めなかった。図11.10/11.11は異なる視点の可視化であることも確認。余白が大きいページは最終組版で検討。旧版の限定目視であり、最終版全ページの目視完了ではない。

## 2026-11-29 前編最終点検（PDF・HTML）

- CI #53（46252032546, f8cbdeb8ac83ca1c3312bd6f0a892bbd503573f7）成功。公式39図、HTML200図、PDF318ページ、図版機械検査エラー0件。全26章の一次レビュー後CI確認済み。
- #53成果物を取得し、実HTML27ページの内部参照2039件（図版200件）、検索インデックス249件、外部リンク310種を集計。内部参照欠落0件。外部リンクの到達性は未検証。ローカルChrome起動後のlocalhostアクセスはERR_BLOCKED_BY_ADMINISTRATORとなり、表示の合否は未確認。
- #50の318ページ縮小一覧を全体目視。#53実PDFの文字座標・内部ジャンプを確認（無効ページ遷移0件）。用紙外候補としてノンブル317ページ分、本文等10ページ（27,94,178,191,194,228,236,261,287,305）を検出。特に261ページの図22.10キャプション下端欠けを拡大表示で確認。章末の短い残りページも確認。縮小一覧は細部の目視を代替しない。
- PDF対策：geometryのincludefootとfootskip、LaTeX限定の表列幅フィルタ、3図（17章温度、20章恒星世代、22章H0比較）の幅・配置調整。ページ番号とページ境界の再診断が必要。
- HTML対策：check_html.pyで目次・全章のローカルファイルとアンカーを必須検査。Chromeの390/820/1280pxの全章診断と代表スクリーンショットをCIで実行するよう追加（非ブロッキング、結果の確認必須）。PDF文字座標のcheck_pdf_layout.pyを追加。どちらもfigure-review成果物へ保存。新CIは未確認。検索操作、ダークモード切替、外部リンク到達性、Safari実機、全図の細部目視は未確認。
- main統合は組版修正後の検証を優先し未実施。

2026-11-29：CI #60（46253111194）成功、公式39図・HTML200図・内部参照2039件・Chrome81画面、PDF333ページ。18枚のHTMLスクリーンショットとPDF該当ページを目視。図17.2・20.3が切断されており図番号198/200、図22.10は改善したが表のヘッダが孤立。LaTeX限定の改ページ3箇所と図番号完全性検査を追加。mainの差分公開・ポータルを維持しPR #146は統合済み、公開run 46266339479では全系統の成果物再利用・公開成功を確認。ポータル前編ステータスを全26章・一次レビュー済みに更新。追加修正後のCI・目視・公開は未確認。

## 2026-11-30 後編第38〜40章の初稿点検
- 章冒頭と各節に既習内容との橋渡し、導出、数値例、適用限界を記載。計量符号 (-,+,+,+) を明記。Lorentz変換と逆変換・間隔不変・四元運動量の不変式、極座標Jacobian・内積・共変成分の検算を追加。出典はOpenStax・Carrollの公開解説（全文の精読は未実施）。自作16図の再生成用座標データを保存。CIによる数値・構造検査、独立した一次内容レビュー、実HTML/PDF目視と公開確認は未完了。初稿点検と正式レビューを区別する。

## 2026-11-30 後編第41〜43章の初稿点検
- 計量符号、曲率の交換順、極座標の非零接続と零曲率、球面の正曲率、Ricci縮約、完全流体の固有系成分、Newton極限の係数を点検。変分法の基本補題、Bianchi恒等式、自由落下原理、Einstein方程式は既知結果・物理的入力と明示。Tong公開講義第1・3・4・5節を参照。自作15図・演習22問・検算。最新CI、独立一次レビュー、目視、公開は未確認。

## 2026-11-30 後編第44〜46章の初稿点検
- 計量符号、真空方程式の成分、弱重力極限、固有時と座標時刻、地平面正則座標、光子球とISCOの極値・安定性、臨界衝突径数、Kerrの符号・無次元化・非回転極限を点検。Kerr計量・ISCO公式は既知結果と区別。Tong公開HTML該当箇所とMNRASのISCO式の公開記述を参照（全文精読ではない）。自作15図、演習21問。構造・数値CI、独立一次レビュー、実物目視・最新公開の確認は未完了。

## 2026-11-30 後編第47〜49章の初稿点検
- TOVの混合成分と局所保存則、圧力の三補正、密度一定解の境界とBuchdahl条件、線形化曲率・波動方程式・TT偏光・差動腕長・チャープ質量の係数、FLRWの曲率次元と赤方偏移・距離定義を点検。TOV解析解のRK4照合をCIに追加。四重極公式・TTゲージ・等方空間分類は既知結果と明記。Tong公開HTML該当箇所・LIGO公式公開記述・TOV文献の検索取得箇所を参照、全文精読ではない。自作15図・演習21問。最新CI、独立一次レビュー、目視、本番公開は未確認。
