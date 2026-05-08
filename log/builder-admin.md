# builder-admin log

## Status

- 初期整理済み

## 事前メモ

- `docs/project/ROOT.md` の `branch / builder-admin` を確認する
- ユーザー確認、投稿確認、投稿削除の管理導線が担当候補
- 権限まわりは backend と接点になるため独断変更しない

## 2026-05-07 初期整理

- `docs/project/ROOT.md` と `docs/project/BRANCH_START.md` を確認
- builder-admin の担当は `apps/dashboard/` と `templates/dashboard/` に置く
- 管理画面は Django admin ではなく独自画面を前提にする
- 管理者向けの一覧、詳細、削除確認、操作後の戻り先を先に分ける
- 認証の中核、投稿モデル、共通レイアウトの構造変更は接点として扱い、独断変更しない

## 管理者が見る画面一覧

### `dashboard:index`

- 目的:
  - 管理者が最初に見る管理トップ
  - ユーザー確認、投稿確認、削除待ち操作へ迷わず移動できる入口にする
- 表示候補:
  - ユーザー総数
  - 投稿総数
  - 公開中投稿数
  - 非公開投稿数
  - 最近の投稿
- 操作:
  - ユーザー一覧へ移動
  - 投稿一覧へ移動
  - 削除確認が必要な投稿へ移動

### `dashboard:user_list`

- 目的:
  - 登録ユーザーを確認する
  - 管理対象の投稿者を見つける
- 表示候補:
  - ユーザー名
  - メールアドレス
  - 管理者フラグ
  - 登録日
  - 投稿数
- 操作:
  - ユーザー詳細へ移動
  - ユーザーに紐づく投稿一覧へ移動
- 初期対応しない操作:
  - ユーザー削除
  - 権限変更
  - パスワード変更

### `dashboard:user_detail`

- 目的:
  - 1人のユーザー情報と投稿状況を確認する
- 表示候補:
  - ユーザー基本情報
  - 投稿一覧
  - 公開中、非公開の内訳
- 操作:
  - 投稿詳細へ移動
  - 投稿削除確認へ移動
  - ユーザー一覧へ戻る

### `dashboard:post_list`

- 目的:
  - 投稿全体を確認する
  - 公開、非公開、投稿者で絞り込める一覧にする
- 表示候補:
  - タイトル
  - 投稿者
  - 公開状態
  - 作成日
  - 更新日
  - 添付の有無
- 操作:
  - 投稿詳細へ移動
  - 投稿削除確認へ移動
  - 投稿者のユーザー詳細へ移動
- 絞り込み候補:
  - 公開状態
  - 投稿者
  - キーワード

### `dashboard:post_detail`

- 目的:
  - 管理者が投稿内容を確認する
  - 削除が必要か判断できる材料を出す
- 表示候補:
  - タイトル
  - 説明文
  - 投稿者
  - 公開状態
  - 代表画像、ファイル、外部 URL
  - 作成日、更新日
- 操作:
  - 投稿一覧へ戻る
  - 投稿者のユーザー詳細へ移動
  - 投稿削除確認へ移動
- 初期対応しない操作:
  - 管理者による投稿編集
  - AI 添削結果の直接編集

### `dashboard:post_delete`

- 目的:
  - 管理者による投稿削除前に確認画面を挟む
  - 誤削除を避ける
- 表示候補:
  - 削除対象のタイトル
  - 投稿者
  - 公開状態
  - 削除後に戻る先
- 操作:
  - 削除実行
  - キャンセルして投稿詳細へ戻る
- 注意:
  - 削除は確認画面を必須にする
  - 投稿者本人の削除導線と共有するか、管理専用ビューに分けるかは backend と相談する

## 管理操作導線

### ユーザー確認導線

1. `dashboard:index`
2. `dashboard:user_list`
3. `dashboard:user_detail`
4. 必要に応じて `dashboard:post_detail`

- 管理者はまずユーザー一覧で対象者を見つける
- ユーザー詳細では、そのユーザーの投稿状況をまとめて確認する
- 初期はユーザー自体への変更操作を置かず、確認と投稿確認への導線に限定する

### 投稿確認導線

1. `dashboard:index`
2. `dashboard:post_list`
3. `dashboard:post_detail`

- 管理者は投稿一覧で公開状態や投稿者を見ながら対象投稿を探す
- 投稿詳細で本文、添付、外部 URL、投稿者情報を確認する
- 投稿詳細から投稿者確認にも戻れるようにする

### 投稿削除導線

1. `dashboard:post_list` または `dashboard:post_detail`
2. `dashboard:post_delete`
3. 削除後は `dashboard:post_list`

- 削除操作は一覧から直接実行せず、必ず確認画面へ送る
- 確認画面には対象投稿の情報を表示する
- キャンセル時は投稿詳細へ戻す
- 削除完了後は投稿一覧へ戻し、完了メッセージを出す

## backend に必要な権限情報

- 管理画面に入れるユーザー判定:
  - 初期候補は Django 標準の `is_staff=True`
  - 将来の独自管理権限は未確定として保留する
- 管理者が見られる投稿範囲:
  - `is_public=True` と `is_public=False` の両方を確認できる必要がある
- 管理者ができる投稿操作:
  - 投稿一覧の閲覧
  - 投稿詳細の閲覧
  - 投稿削除
- 初期は固定しない権限:
  - ユーザー削除
  - ユーザー権限変更
  - 管理者による投稿編集
- 必要な backend 接点:
  - `User.is_staff` または同等の管理者判定
  - `portfolio.Post.author`
  - `portfolio.Post.is_public`
  - `portfolio.Post.created_at`
  - `portfolio.Post.updated_at`
  - 投稿削除後のリダイレクト先

## `templates/base.html` との接点

- 管理画面への入口:
  - ログイン中かつ管理権限ありの場合だけ、共通ナビに管理画面リンクを出す候補
- 共通レイアウト:
  - 管理画面も `templates/base.html` を継承する候補
  - ただし共通ナビの構造変更は builder-admin 単独では行わない
- 表示メッセージ:
  - 削除完了、権限エラー、対象なしのメッセージ表示は共通メッセージ領域に依存する候補
- CSS:
  - 管理画面専用の細かな見た目は `templates/dashboard/` と今後の静的ファイル方針に合わせる
  - 共通 CSS の変更は builder-frontend、rules と接点になる

## URL 候補

- `dashboard/`
  - 管理トップ
- `dashboard/users/`
  - ユーザー一覧
- `dashboard/users/<int:pk>/`
  - ユーザー詳細
- `dashboard/posts/`
  - 投稿一覧
- `dashboard/posts/<int:pk>/`
  - 投稿詳細
- `dashboard/posts/<int:pk>/delete/`
  - 投稿削除確認、削除実行

## テンプレート候補

- `templates/dashboard/index.html`
- `templates/dashboard/user_list.html`
- `templates/dashboard/user_detail.html`
- `templates/dashboard/post_list.html`
- `templates/dashboard/post_detail.html`
- `templates/dashboard/post_confirm_delete.html`

## 要確認・保留

- `dashboard` の URL 接続を `config/urls.py` に追加するタイミング
- 管理権限を `is_staff` だけで判定してよいか
- 管理者による投稿削除を物理削除にするか、将来の論理削除を考慮するか
- 削除後に AI 支援ログや添付ファイルをどう扱うか
- 管理者による投稿編集を初期範囲外として確定してよいか

## 2026-05-07 骨組み実装

- `apps/dashboard/` を追加
  - `apps.py`
  - `urls.py`
  - `views.py`
  - `migrations/__init__.py`
- `templates/dashboard/` を追加
  - `_base.html`
  - `index.html`
  - `user_list.html`
  - `user_detail.html`
  - `post_list.html`
  - `post_detail.html`
  - `post_confirm_delete.html`
- 管理トップ、ユーザー一覧、ユーザー詳細、投稿一覧、投稿詳細、投稿削除確認の導線を実装
- 管理画面の権限制御は初期方針どおり `is_staff=True` を利用
- 投稿一覧は公開状態とキーワードで絞り込み可能にした
- 削除操作は確認画面を必須にした
- 動作接続のため、接点ファイルとして `config/settings/base.py` と `config/urls.py` に dashboard を追加

## 2026-05-07 backend 権限制御との接続整理

- dashboard のアクセス判定を backend 共通層の `can_use_dashboard(user)` に寄せた
- 未ログインユーザーはログイン画面へリダイレクトする
- ログイン済みだが staff ではないユーザーは 403 にする
- dashboard の投稿取得を `posts_for_dashboard(user)` に寄せた
- ユーザー詳細に出す投稿一覧も dashboard 用 selector 経由にした
- dashboard の削除実行前に `can_delete_post(user, post)` を確認するようにした
- 接続条件を確認するため `apps/dashboard/tests.py` を追加
  - 未ログイン時のログイン誘導
  - 一般ユーザーの 403
  - staff の管理トップ、ユーザー一覧、投稿一覧表示
  - staff が非公開投稿を一覧確認できること
  - staff が dashboard から投稿削除できること
- 確認結果:
  - `python3 manage.py check` 成功
  - `python3 manage.py test apps.dashboard` 成功
  - `python3 manage.py test` 成功

## 2026-05-07 画像作品、アプリ作品の管理確認導線整理

### 前提確認

- `docs/project/ROOT.md` では、ポートフォリオ投稿を「画像作品」と「アプリ作品」の 2 系統として扱う方針
- `docs/project/BRANCH_START.md` では、学校管理者は投稿とユーザーを管理する利用者として定義されている
- builder-admin の担当は `apps/dashboard/` と `templates/dashboard/` の管理導線、管理操作 UI
- 認証、投稿モデル、URL 接続は backend との接点として扱う
- 現行 `portfolio.Post` の作品関連フィールド:
  - `image`: 画像作品、または代表画像の候補
  - `file`: アプリ作品ファイル、または作品ファイルの候補
  - `external_url`: アプリ作品の公開 URL、デモ URL、GitHub URL などの候補
  - `is_public`: 企業閲覧者に見せるかどうかの確認軸
- 現行モデルには `work_type` や `category` のような作品種別フィールドはまだない
- そのため管理画面では初期仮置きとして、次の見分け方を使う:
  - `image` がある投稿は「画像確認が必要な投稿」として扱う
  - `file` または `external_url` がある投稿は「アプリ確認が必要な投稿」として扱う
  - 両方ある投稿は、画像作品とアプリ作品の両方の確認観点を出す
  - どちらもない投稿は、作品添付不足の確認対象として扱う

### 学校管理者が投稿一覧で確認できる必要があること

- 生徒、投稿、公開状態を一覧上で素早く確認できること
  - 投稿タイトル
  - 投稿者
  - 公開、非公開
  - 作成日、更新日
- 画像作品かアプリ作品かを一覧で見分けられること
  - 画像あり
  - ファイルあり
  - 外部 URL あり
  - 添付なし
- 学校管理者が優先確認すべき投稿を絞り込めること
  - 公開状態
  - 投稿者名、メール、タイトル、本文キーワード
  - 将来候補として作品種別
- 企業閲覧前の確認として、公開中投稿に添付や URL があるか見えること
- 非公開投稿も学校管理者が確認できること
- 一覧から詳細確認へ進めること
- 一覧から削除確認へ直接進める場合も、削除実行は確認画面を必ず挟むこと

### 学校管理者が投稿詳細で確認できる必要があること

- 投稿の基本情報:
  - タイトル
  - 説明文
  - 投稿者
  - 公開状態
  - 作成日、更新日
- 画像作品としての確認項目:
  - 画像ファイルが登録されているか
  - 画像のリンクまたはプレビューに到達できるか
  - 画像だけで作品内容を確認できるか、説明文の補足が必要か
- アプリ作品としての確認項目:
  - アプリ作品ファイルが登録されているか
  - 外部 URL が登録されているか
  - URL が企業閲覧者に見せられる形式か
  - ファイル作品の場合、学校管理者が確認できる導線があるか
- 投稿者確認への戻り先:
  - 投稿詳細からユーザー詳細へ移動できること
  - ユーザー詳細から同じ生徒の他投稿も確認できること
- 管理操作:
  - 削除確認へ進めること
  - 初期範囲では管理者による投稿編集は置かない
  - 投稿内容の修正が必要な場合は、生徒側の編集導線または後続仕様で扱う

### 学校管理者が削除確認で確認できる必要があること

- 削除対象を誤らないため、最低限次を表示すること:
  - 投稿タイトル
  - 投稿者
  - 公開状態
  - 画像、ファイル、外部 URL の有無
- 画像作品、アプリ作品のどちらを削除するのか判断できること
- 公開中投稿を削除する場合、企業閲覧画面からも消えることを管理者が理解できる表示が必要
- 削除実行とキャンセルを明確に分けること
- キャンセル時は投稿詳細へ戻すこと
- 削除完了後は投稿一覧へ戻すこと
- 削除後の添付ファイル実体削除や AI 支援ログの扱いは backend、rules 側の保留事項として扱う

### 現行 dashboard 実装との照合

- 投稿一覧:
  - `DashboardPostListView`
  - URL 名: `dashboard:post_list`
  - パス: `dashboard/posts/`
  - 投稿取得: `posts_for_dashboard(self.request.user)`
  - 現在できていること:
    - staff は全投稿を確認できる
    - 公開、非公開で絞り込みできる
    - タイトル、本文、投稿者名、メールで検索できる
    - 一覧から詳細、削除確認へ進める
    - `image` `file` `external_url` のいずれかがあるかは「添付あり」として表示できている
  - 追加整理が必要なこと:
    - 画像あり、ファイルあり、外部 URL ありを一覧で分けて見せる
    - 作品種別での絞り込みは、現行モデルに種別フィールドがないため未実装

- 投稿詳細:
  - `DashboardPostDetailView`
  - URL 名: `dashboard:post_detail`
  - パス: `dashboard/posts/<int:pk>/`
  - 投稿取得: `posts_for_dashboard(self.request.user)`
  - 現在できていること:
    - staff は公開、非公開を問わず投稿詳細を確認できる
    - 投稿者のユーザー詳細へ移動できる
    - 削除確認へ移動できる
    - `image` `file` `external_url` のリンク表示がある
  - 追加整理が必要なこと:
    - 画像作品向けに画像プレビューまたは画像確認状態を見せる
    - アプリ作品向けにファイル、外部 URL、動作確認用リンクを分けて見せる
    - 添付なし投稿を確認不足として目立たせる

- 削除確認:
  - `DashboardPostDeleteView`
  - URL 名: `dashboard:post_delete`
  - パス: `dashboard/posts/<int:pk>/delete/`
  - 投稿取得: `posts_for_dashboard(self.request.user)`
  - 削除前権限確認: `can_delete_post(self.request.user, post)`
  - 削除後遷移: `dashboard:post_list`
  - 現在できていること:
    - staff のみ削除確認に入れる
    - 削除前に確認画面を挟む
    - 削除後は投稿一覧へ戻る
  - 追加整理が必要なこと:
    - 削除対象が画像作品かアプリ作品かを確認画面で分かるようにする
    - 画像、ファイル、外部 URL の有無を削除確認画面に出す
    - 公開中投稿の削除であることを明示する

### backend 権限制御との照合

- 管理画面アクセス:
  - backend 共通関数: `can_use_dashboard(user)`
  - 条件: `user.is_authenticated and user.is_staff`
  - dashboard 側: `StaffRequiredMixin.test_func()` で利用済み
  - 未ログイン: `LoginRequiredMixin` によりログイン画面へリダイレクト
  - ログイン済み非 staff: `PermissionDenied` により 403
- 管理画面の投稿取得:
  - backend selector: `posts_for_dashboard(user)`
  - staff なら `Post.objects.select_related("author")`
  - staff でなければ `Post.objects.none()`
  - dashboard 側の一覧、詳細、削除確認で利用済み
- 投稿削除権限:
  - backend 共通関数: `can_delete_post(user, post)`
  - 現行条件: `can_edit_post(user, post)` と同じ
  - `can_edit_post` は投稿者本人または staff を許可
  - dashboard 側では staff 入口に加えて、削除対象取得後に `can_delete_post` を確認済み
- 注意:
  - 現行 backend では投稿者本人も公開側の削除導線で削除可能
  - dashboard 側は staff 専用入口なので、学校管理者の管理削除として扱える
  - 学校管理者以外の一般ユーザーが dashboard URL へ直接アクセスしても投稿一覧は見えない

### URL 接続条件との照合

- `config/urls.py` で `dashboard/` は `apps.dashboard.urls` に接続済み
- dashboard URL 名:
  - `dashboard:index`
  - `dashboard:user_list`
  - `dashboard:user_detail`
  - `dashboard:post_list`
  - `dashboard:post_detail`
  - `dashboard:post_delete`
- 投稿一覧、投稿詳細、削除確認の管理導線は dashboard 名前空間内で完結している
- 共通ナビから dashboard へ入る導線は `templates/base.html` の担当になるため、builder-frontend との接点
- `config/urls.py` の追加、変更は builder-backend 主担当のため、builder-admin は現在の接続状況を前提に照合だけ行う

### backend、rules へ戻す保留事項

- 作品種別フィールドを `Post` に追加するか
  - 候補: `work_type = image / app`
  - 現行の `image` `file` `external_url` だけでは作品種別の確定判定が難しい
- 画像作品の必須条件:
  - `image` 必須にするか
  - 画像作品でも `external_url` を許可するか
- アプリ作品の必須条件:
  - `file` と `external_url` のどちらを必須にするか
  - 両方任意のままにするか
  - GitHub URL、デモ URL、ZIP ファイルなどを分けるか
- 削除方式:
  - 現行は物理削除
  - 学校管理向けには将来、非公開化や削除理由保存も候補
- 添付ファイル削除:
  - DB レコード削除後にアップロード済みファイルをどう扱うかは未確定
- 企業閲覧者に見せる前の承認状態:
  - 現行は `is_public` のみ
  - 学校承認済み、要修正、確認待ちのような状態管理は未実装

### 管理導線の次アクション候補

- `templates/dashboard/post_list.html` で添付状態を「画像」「ファイル」「URL」「なし」に分けて表示する
- `templates/dashboard/post_detail.html` で画像作品、アプリ作品の確認ブロックを分ける
- `templates/dashboard/post_confirm_delete.html` に添付状態と公開中削除の注意を追加する
- backend 側で作品種別フィールドが追加されたら、投稿一覧に作品種別フィルタを追加する

## 2026-05-07 work_type 明示と学校管理観点の追加整理

### tester 指摘への対応

- tester から、画像作品とアプリ作品は公開側では区別できているが、管理画面では投稿一覧と投稿詳細の区別が弱いと確認された
- tester から、管理者、生徒、企業閲覧者の入口、メニュー、見える情報、操作権限の分離は今後の改善対象と指摘された
- tester から、アプリ作品はリンク導線中心で、稼働状態やデモ到達性が画面だけでは判断しにくいと指摘された
- ROOT では「画像作品」と「アプリ作品」の 2 系統を想定しているため、管理画面でも `work_type` を明示する方針にした

### 実装した管理画面整理

- 投稿一覧 `templates/dashboard/post_list.html`
  - `work_type` の列を追加
  - `画像作品` / `アプリ作品` のバッジを表示
  - 作品種別フィルタを追加
  - 添付状態を `画像` `ファイル` `URL` `なし` に分けて表示
- 投稿詳細 `templates/dashboard/post_detail.html`
  - タイトル付近に `work_type` バッジを追加
  - `生徒投稿の確認` ブロックを追加
  - `企業閲覧公開の確認` ブロックを追加
  - 画像作品では画像プレビュー、画像ファイル、補助ファイル、関連 URL を確認する構成にした
  - アプリ作品ではデモ / 公開 URL、提出ファイル、代表画像を確認する構成にした
  - アプリ作品で `external_url` がない場合は、企業閲覧者が動作確認できる URL 不足として警告を出す
- dashboard view
  - `work_type` クエリで投稿一覧を絞り込める状態を利用
  - backend selector の `filter_by_work_type()` と `posts_for_dashboard()` を前提にした
- dashboard test
  - `work_type` 表示
  - `work_type` 絞り込み
  - 投稿詳細の作品種別別確認ブロック
  - 上記を `apps/dashboard/tests.py` に追加

### 作品種別ごとの管理者確認項目

#### 画像作品

- 投稿一覧で確認すること:
  - `work_type` が `画像作品` であること
  - 画像添付があること
  - 公開状態が意図どおりであること
  - 投稿者が誰か分かること
- 投稿詳細で確認すること:
  - 画像プレビューで作品の見た目を確認できること
  - 画像ファイルへのリンクがあること
  - 説明文が企業閲覧者に伝わる内容になっていること
  - 補助ファイルや関連 URL がある場合に確認できること
- 不足時に見るべきこと:
  - `work_type=image` なのに `image` がない投稿は、公開前に修正対象

#### アプリ作品

- 投稿一覧で確認すること:
  - `work_type` が `アプリ作品` であること
  - `URL` または `ファイル` の添付状態が見えること
  - 公開状態が意図どおりであること
  - 投稿者が誰か分かること
- 投稿詳細で確認すること:
  - デモ / 公開 URL が登録されていること
  - 提出ファイルがある場合に確認できること
  - 代表画像がある場合に確認できること
  - 説明文だけでアプリの目的や操作内容が伝わること
- 不足時に見るべきこと:
  - `work_type=app` なのに `external_url` がない投稿は、企業閲覧前に確認対象
  - アプリの稼働状態、デモの有効期限、ログイン要否は現行データだけでは判断できない

### 生徒投稿を学校が管理する観点

- 現在足りている情報:
  - 投稿者
  - 投稿タイトル
  - 説明文
  - 作品種別 `work_type`
  - 画像、ファイル、外部 URL
  - 公開状態
  - 作成日、更新日
  - 投稿者別の投稿一覧
- 現在不足している情報:
  - 生徒の所属クラス、コース、期などの学校管理用属性
  - 投稿の確認状態
    - 未確認
    - 確認済み
    - 要修正
    - 公開承認済み
  - 学校側の確認者
  - 確認日時
  - 修正依頼コメント
  - 削除理由、非公開理由
  - 作品種別ごとの提出要件を満たしたかどうかのチェック結果

### 企業閲覧公開を学校が管理する観点

- 現在足りている情報:
  - `is_public` による公開、非公開
  - 企業閲覧に必要なタイトル、説明文
  - 画像作品の画像ファイル
  - アプリ作品の外部 URL または提出ファイル
  - 投稿更新日時
- 現在不足している情報:
  - 学校承認済みかどうか
  - 企業公開用の表示可否と、生徒本人の下書き状態の分離
  - 企業閲覧者専用の入口、認証要否、表示範囲
  - アプリ作品のデモが実際に稼働しているかどうか
  - 外部 URL の種別
    - デモ URL
    - GitHub URL
    - 紹介ページ URL
  - 外部 URL の安全性、期限切れ、アクセス制限の確認状態
  - 画像作品のサムネイル、代表画像、補助画像の区別

### backend / rules へ戻す必要がある点

- 学校管理者の確認状態を `Post` に持たせるか、別モデルにするか
- `is_public` だけで企業公開を扱うか、学校承認状態を別に持たせるか
- 生徒の所属情報を Django 標準 `User` だけで足りるとするか、`Profile` を追加するか
- アプリ作品の `external_url` をデモ URL と GitHub URL に分けるか
- 画像作品の追加画像、サムネイルを今後扱うか
- 削除ではなく非公開化、差し戻し、修正依頼の管理操作を追加するか

### 確認結果

- `python3 manage.py check` 成功
- `python3 manage.py test apps.dashboard` 成功
- `python3 manage.py test` 成功
- `python3 manage.py test` 成功

## 2026-05-07 AI なし前提での管理画面見直し

### 前提変更

- ユーザー指示により、AI 機能は当面の実装対象から外す
- builder-admin では、管理画面上の確認項目を AI 生成、添削、評価に依存させない
- 学校管理者の確認対象は、生徒投稿、作品種別、添付、公開状態、削除確認に絞る
- `docs/project/ROOT.md` には AI の記載が残っているが、現在の管理画面要件では AI を管理導線の前提にしない

### dashboard 実装の確認結果

- `apps/dashboard/`:
  - AI 関連モデル、AI view、AI service への import はない
  - 投稿取得は `posts_for_dashboard(user)` のみを利用
  - 権限制御は `can_use_dashboard(user)` と `can_delete_post(user, post)` のみを利用
  - AI 実行履歴や AI 評価結果を前提にした queryset はない
- `templates/dashboard/`:
  - AI 生成文、添削結果、作品評価を表示する箇所はない
  - 投稿一覧は `work_type`、公開状態、添付状態、投稿者、更新日を表示
  - 投稿詳細は生徒投稿、企業閲覧公開、画像作品 / アプリ作品の確認項目を表示
  - 削除確認は投稿タイトル、投稿者、公開状態を表示
- 現行 dashboard 実装は、AI なし前提でも動作上の依存はない

### 過去ログ内の AI 前提項目の扱い

- 過去ログにある「AI 添削結果の直接編集」は、当面の管理画面対象外とする
- 過去ログにある「削除後に AI 支援ログをどう扱うか」は、AI 機能凍結中は管理画面の確認対象外とする
- 将来 AI 機能を再開する場合は、builder-backend / rules 側で AI ログや評価結果の扱いを再定義してから、builder-admin 側に戻す

### AI なし前提で管理者が確認すべき情報

#### 投稿一覧

- 投稿タイトル
- 投稿者
- 作品種別 `work_type`
  - 画像作品
  - アプリ作品
- 公開状態
  - 公開中
  - 非公開
- 添付状態
  - 画像
  - ファイル
  - URL
  - なし
- 更新日
- 詳細確認への導線
- 削除確認への導線

#### 投稿詳細

- 投稿タイトル
- 投稿者
- 作品種別 `work_type`
- 説明文
- 作成日、更新日
- 企業閲覧公開の状態
- 画像作品の場合:
  - 画像プレビュー
  - 画像ファイル
  - 補助ファイル
  - 関連 URL
- アプリ作品の場合:
  - デモ / 公開 URL
  - 提出ファイル
  - 代表画像
- 投稿者詳細への導線
- 削除確認への導線

#### 削除確認

- 削除対象の投稿タイトル
- 投稿者
- 公開状態
- 作品種別
- 画像、ファイル、URL の有無
- 公開中投稿を削除する場合の注意
- キャンセル導線
- 削除実行導線

### AI なし前提で不足している情報

- 投稿確認状態:
  - 未確認
  - 確認済み
  - 要修正
  - 公開承認済み
- 学校側の確認者
- 学校側の確認日時
- 修正依頼コメント
- 削除理由、非公開理由
- 企業公開用の承認状態
- アプリ作品のデモ URL が実際に動くかどうかの確認状態
- 画像作品の代表画像と補助画像の区別

### 次の整理候補

- `templates/dashboard/post_confirm_delete.html` からも、作品種別と添付状態を確認できるようにする
- AI なし前提では、管理画面に AI 評価や添削欄を追加しない
- 公開承認や要修正などの学校管理状態を追加する場合は、backend / rules でデータ構造を決めてから dashboard に反映する

## 2026-05-07 AI 支援対象外に伴う管理画面集中整理

### 確認結果

- `apps/dashboard/` と `templates/dashboard/` を再確認した
- 管理画面実装には AI 関連 import、AI 実行、AI 結果表示、AI 評価説明は残っていない
- 検索上、dashboard 配下にある `ai` 文字列は `email`、`DetailView`、`container` などの通常語だけで、AI 機能の依存ではない
- 管理画面の実体は次の 3 導線に集中している
  - 投稿確認
  - 利用者確認
  - 削除確認

### 整理した内容

- `templates/dashboard/post_confirm_delete.html` を更新
  - 削除確認に作品種別を追加
  - 削除確認に添付状態を追加
    - 画像
    - ファイル
    - URL
    - なし
  - 公開中投稿を削除する場合、企業閲覧側から確認できなくなる注意を表示
- `apps/dashboard/tests.py` を更新
  - 削除確認画面に作品種別、公開状態、URL、企業閲覧側への注意が出ることを確認

### AI なし前提で残す管理画面の確認対象

- 投稿確認:
  - 投稿タイトル
  - 投稿者
  - 作品種別
  - 説明文
  - 公開状態
  - 画像、ファイル、URL
  - 作成日、更新日
- 利用者確認:
  - ユーザー名
  - メール
  - 管理者 / 一般の区分
  - 投稿数
  - 登録日
  - ユーザー別投稿一覧
- 削除導線:
  - 削除対象の投稿タイトル
  - 投稿者
  - 作品種別
  - 公開状態
  - 添付状態
  - 公開中削除の影響
  - キャンセル
  - 削除実行

### 対象外にするもの

- AI 生成文の確認
- AI 添削結果の確認
- AI 作品評価の確認
- AI 支援ログの削除時連動
- AI モデル、API、プロンプトに関する管理画面説明

### 確認結果

- `python3 manage.py check` 成功
- `python3 manage.py test apps.dashboard` 成功
