# 世界化学コレクション 実験イラスト実装引き継ぎ

更新日: 2026-11-29

## 対象と作業範囲

素材リポジトリ `koutay88/chemistry-game-assets` の `89` 件の実験イラストを実装候補として整理した。ゲーム本体 `koutay88/chemistry-collection` のコード、公開版、Sites配信には変更を加えていない。

検査前の `verified-development` は `0d771ca5b9808e2b028ffb581f1110a444824677`、その親の素材コミットは `b2317621953ec1d91cd8116eda7dd3dc34634b3e` だった。候補は検証専用ブランチ `dev/illustration-final-20261129` に登録した。検証ブランチのActionsは成功し、`verified-development` の参照先は切り替えていない。

## 素材一覧

- manifestの実験画像マッピング: **89件**
- WebP参照: **89件**。PNG参照: **0件**
- 画像の読込み失敗 / 欠落 / 空ファイル: **0件**
- サイズ合計: **8,010,304 B**
- 512×512: **87件**
- 1536×1024: **2件**（`saltWaterElectrolysis`、`sulfurCrystalAnalysis`。以前から存在する横長素材のため、勝手に切り抜き・縮小せず保持）
- 透過: **89件すべてにアルファチャンネルと完全透明画素あり**
- アンチモン: `antimonyStep01` と `antimonyStep02`、各512×512、透過WebP
- 再結晶: 工程1/2を lossless WebP に変換し、画素データが原PNGと完全一致することを確認。PNG原本は削除していない。

各キー、参照パス、寸法、バイト数、アルファ範囲、SHA-256は `experiment-illustration-qa.csv` に記録した。全118元素の章・レベル・原料・研究分類と推奨画像キーは `experiment-illustration-element-map.csv` に記録した。

## 自動検査と目視検査

自動検査では、89件のmanifest登録、参照先の一意性、全件WebP、存在・空ファイル・画像読込み、幅高さの妥当範囲、透過チャンネルと透明画素を検査する。アンチモンと再結晶は512×512を必須条件にした。既存の `scripts/validate-development.py` に加えて `scripts/validate-experiments.py` を追加し、`.github/workflows/validate-development.yml` から両方を実行する。

目視では89件の一覧シートを確認し、背景を白で合成して欠損、明らかな破損、透過境界、工程の連続性を確認した。全体の画風・レンダリング品質は揃っている。自動検査・目視ともに、素材表示を妨げる問題は見つからなかった。画像内に描かれた装置構成の科学的正確性は以下の留保を参照。

## 科学的整合性のレビュー

- アンチモン: 輝安鉱（Sb₂S₃）を原料とする分析・前処理、還元・製錬の流れは妥当な題材。USGSは輝安鉱などの硫化鉱を対象とする還元雰囲気の製錬、酸化揮発焙焼後の還元、鉄による置換回収等を記載している。画像は前処理・分析室と工業用還元設備を表す挿絵であり、特定の温度、反応式、収率を説明する図ではない。
- 再結晶: 工程1の加熱溶解と工程2の冷却・結晶化は基本原理に合う。結晶の回収・洗浄・乾燥は画像だけでは表現していない。
- 章1/2: 元素名または研究分類に対応する画像を優先し、汎用装置は研究工程を表す候補とした。元素固有の反応式や個別元素の製造条件まで表すものではない。
- 章3: `照射`、`崩壊`、`生成物分析`、`融合`に各画像群を割当て、原子核研究ミニゲームのテーマとの整合を確認した。研究設備の概念図・模式図として扱い、安定な通常物質の製造工程や特定同位体の実験手順と誤解させない表示が必要。
- 未解決: 第3章の各元素・同位体と個別イラストの一対一対応、具体的な反応・生成物との一致は、ゲーム内ミニゲーム仕様と表示箇所を開発担当が照合する必要がある。元素対応表の工程共通・概念補助は、ゲーム実装済みを意味しない。

科学的な参照: USGS, *Mineral Commodity Profiles: Antimony* (https://pubs.usgs.gov/of/2003/of03-019/of03-019.pdf); Chemistry LibreTexts, *Recrystallization Techniques* (https://chem.libretexts.org/Courses/Southern_Illinois_University_Edwardsville/Inorganic_Chemistry_Laboratory_Manual_-_Version_1.0/03%3A_Technical_Guides/3.05%3A_Recrystallization_Techniques).

## ゲームコードの接続状況

事前調査で表示用コードとの接続を確認済みなのは、銅・粉砕、銅・酸化、銅・抽出、塩水の電気分解、硫黄の結晶分析の5件。旧87件の残り82件は接続状況未確認。今回追加したアンチモン2件を含む残り84件も、今回の素材整備では接続を確認していない。「未実装」とは断定しない。

## 開発担当への実装依頼

1. `experiment-illustration-element-map.csv` の候補と実際のミニゲーム・研究対象を照合する。
2. 89キーそれぞれのmanifest参照とゲーム内表示箇所を確認する。特に第3章の照射・崩壊・生成物分析・融合の各画面を確認する。
3. 既存の5接続確認済み画像を回帰確認し、残り84件は表示コードと実画面で確認する。
4. 候補を採用する場合は、担当者間で `dev/illustration-final-20261129` から `development` への反映を調整し、CI成功を確認する。必要な合意を経るまで `verified-development` を切り替えない。
5. 公開版・`main`・ゲーム本体には別の明示承認がない限り変更を加えない。

## 結果欄

- 素材登録コミット: `ac4f3122d396433ca8114defbcdc74584fde8d53`（`dev/illustration-final-20261129`）
- GitHub Actions Run ID: `46180664404`（成功。既存データ検査・89枚検査が完了。昇格ステップはスキップ）
- Google Drive: [実装用89枚_WebP_20261129](https://drive.google.com/drive/folders/100LzAgxh40huomGjo38fzyPS4rUDoKfx) に89画像を個別登録済み。対応表・QA CSV・引き継ぎ書・89枚ZIPも同フォルダに登録済み。
- 開発版へのリリース切替: 未実施。最新の `verified-development` は `0d771ca5b9808e2b028ffb581f1110a444824677` のまま。
