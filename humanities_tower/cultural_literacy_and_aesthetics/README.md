# 文化的教養と美意識

芸術・文学・思想から暮らしの空間を考える。全8部32章・付録A〜Hの初稿。本文と図版の増補・精査・組版は未完了。

- [設計・全体目次](DESIGN.md)
- [進捗](PROGRESS.md)
- [レビュー](REVIEW.md)
- [図版台帳](research/figures.json)
- [鑑賞候補100件](research/art_catalog.json)
- [詩歌100件索引](research/poetry_catalog.json)

Quarto・Python 3・日本語LuaLaTeX（Noto CJK）を用意し、教材ディレクトリで実行する。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/check.py
python3 scripts/fetch_images.py
quarto render
```

画像取得にはWikimedia Commons API・画像配布サーバーへの接続が必要。全外部図版の取得先をCommonsに限定する（所蔵館情報は本文出典として維持）。出力は _book/。初稿段階では公開用生成物をコミットしない。
