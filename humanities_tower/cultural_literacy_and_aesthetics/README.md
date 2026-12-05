# 文化的教養と美意識

芸術・文学・思想から暮らしの空間を考える。全8部32章予定。現在は第I〜III部12章の初稿。

- [設計・全体目次](DESIGN.md)
- [進捗](PROGRESS.md)
- [レビュー](REVIEW.md)
- [図版台帳](research/figures.json)

Quarto・Python 3・日本語LuaLaTeX（Noto CJK）を用意し、教材ディレクトリで実行する。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/check.py
python3 scripts/fetch_images.py
quarto render
```

画像取得にはWikimedia Commons API・画像配布サーバーへの接続が必要。既存の同一作品が未同定の6点だけMet APIを暫定利用する。新規画像はCommonsに限定。出力は _book/。初稿段階では公開用生成物をコミットしない。
