# 教科書の独立ビルド・共通Pages公開

公開URLは従来のまま。4系統の個別PR CIとmainの差分公開を区別する。

| 系統 | URL |
|---|---|
| 場の量子論 | / |
| 数理論理学 | /logic/ |
| 宇宙物理二巻 | /cosmic/ と /cosmic-physics/ |
| ニュートリノ | /neutrino/ |

mainでは各入力のGit tree/blobをハッシュ化し、専用Releaseの一致するZIPを優先する。初回のみ公開成功run 46251738352をハッシュ一致・期限内の条件で再利用する。不一致/欠落時はその系統だけビルドする。新規成功版を保存し、全5冊を検査して単一Pages artifactとして公開する。

一部ビルド失敗時、検証済み旧版がある系統は旧版を保持し他の成功版を公開する。旧版が確保できない場合は既存Pagesを上書きしない。部分公開はCI失敗を明示する。公開の textbook-versions.json で各系統の実際の原稿コミットと要求ハッシュ、current/fallback、再利用方式を確認できる。textbook-version.txt はサイト組立コミット。

手動の全冊再生成は共通workflowの force_rebuild=true。通常は不要。保存済みZIPは成功版の復元に用いる。ハッシュ別assetは自動削除しない（保管量を確認し、必要なら別PRで整理する）。新規PRからReleaseやPagesは更新しない。

検証: python3 scripts/test_publish_textbooks.py（外部通信なし）。実際の初回公開と各系統の差分更新・失敗時挙動はActionsログと公開manifestで確認する。

## 2026-11-29 障害対応
初回本番run 46254819143のRelease作成がHTTP 403で失敗。個別ビルド成功済みartifactは再利用対象（mainの祖先、対象ジョブ成功、入力一致、期限内のみ）。直近main共通CI履歴と既知の復旧元から検索する。Release保存は公開後の独立archiveジョブへ移動し、失敗しても公開を止めない。保存失敗時はActionsの期限内artifactを再利用し、期限切れ時は必要な系統を再ビルドする。公開manifestのmode=artifactで再利用を確認できる。PR生成物は本番再利用しない。
