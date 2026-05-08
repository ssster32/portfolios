# builder-backend log

## Status

- 初期整理済み

## 事前メモ

- `docs/project/ROOT.md` の `branch / builder-backend` を確認する
- Django 認証、投稿 CRUD、AI 連携が担当候補
- `settings.py` と URL は接点候補として扱う

## 2026-05-07 初期整理

- `docs/project/ROOT.md` と `docs/project/BRANCH_START.md` を確認
- builder-backend の担当は Django の認証、投稿 CRUD、DB モデル、AI 接続層
- 主担当範囲は `apps/accounts/` `apps/portfolio/` `apps/ai_assist/` と `log/builder-backend.md`
- `config/settings/base.py` と `config/urls.py` は接点ファイルのため、変更候補だけを整理する
- 公開画面の見た目、管理画面専用 UI、共通レイアウトの構造変更は担当外

## アプリ責務

### `apps/accounts/`

- 目的:
  - 訓練生の登録、ログイン、ログアウトを扱う
  - Django 標準 `User` を基本に、初期実装では認証の中核を複雑化しない
- 担当するもの:
  - 新規登録フォーム
  - 新規登録ビュー
  - ログイン、ログアウトの URL 接続
  - ログイン後、ログアウト後の遷移先設定案
- 担当しないもの:
  - 管理者専用のユーザー確認 UI
  - 独自権限体系の確定
  - プロフィール詳細や通知など初期範囲外の機能
- 他アプリとの接点:
  - `portfolio.Post.author` で投稿者として参照される
  - `dashboard` 側では `is_staff` または将来の管理権限判定に利用される

### `apps/portfolio/`

- 目的:
  - 作品投稿の一覧、詳細、作成、編集、削除を扱う
  - 投稿データの中心となるモデルを持つ
- 担当するもの:
  - 投稿モデル
  - 投稿フォーム
  - 投稿 CRUD のビュー
  - 投稿者本人だけが編集、削除できる権限制御
  - 公開状態による一覧、詳細の表示制御案
- 担当しないもの:
  - 投稿本文の AI 生成、添削処理そのもの
  - 管理者向け投稿確認画面の UI
  - フロント側のカードやフォームの見た目
- 他アプリとの接点:
  - `accounts` のユーザーを投稿者として参照する
  - `ai_assist` に投稿タイトル、説明文、目的などを渡す
  - `dashboard` から投稿確認、削除対象として参照される

### `apps/ai_assist/`

- 目的:
  - 投稿本文の生成と添削に責務を限定する
  - AI API の呼び出し、入出力整形、結果保存の境界を持つ
- 担当するもの:
  - AI 生成、添削用のサービス層
  - AI 実行ビューまたはエンドポイント
  - AI 入力フォームまたはリクエスト検証
  - 実行結果、失敗理由、利用目的の記録案
- 担当しないもの:
  - 投稿 CRUD の主処理
  - AI 操作用 UI の見た目
  - 使用モデルや認証方法の最終確定
- 他アプリとの接点:
  - `portfolio.Post` に紐づけて本文改善を行う
  - フロント側へ生成結果、添削結果、エラーを返す

## モデル案

### 初期実装で作る候補

#### `portfolio.Post`

- 役割:
  - 訓練生の作品投稿を表す中心モデル
- フィールド案:
  - `author`: `settings.AUTH_USER_MODEL` への `ForeignKey`
  - `title`: 作品タイトル
  - `description`: 作品説明、投稿本文
  - `image`: 代表画像、初期は任意
  - `file`: 作品ファイル、初期は任意
  - `external_url`: 作品 URL、初期は任意
  - `is_public`: 公開状態
  - `created_at`: 作成日時
  - `updated_at`: 更新日時
- 制約、運用案:
  - 一覧表示は `is_public=True` を基本にする
  - 自分の投稿は非公開でも詳細、編集できる方針にする
  - `image`、`file`、`external_url` の必須条件は未確定のためフォーム側で後続判断

#### `ai_assist.AiAssistLog`

- 役割:
  - AI 支援の実行履歴を残す
- フィールド案:
  - `user`: 実行ユーザー
  - `post`: 対象投稿への `ForeignKey`、投稿作成前の生成も考慮するなら任意
  - `mode`: `generate` または `review`
  - `input_text`: AI に渡した入力
  - `output_text`: AI の返答
  - `status`: `success` または `failed`
  - `error_message`: 失敗時の理由
  - `created_at`: 実行日時
- 制約、運用案:
  - 初期は監査とデバッグ用途に限定する
  - API キーや機密情報は保存しない
  - 使用モデル名を保存するかは AI 接続方式確定後に判断する

### 初期実装では作らない候補

- `accounts.Profile`
  - 表示名、所属クラス、自己紹介などが必要になった時点で追加する
  - 初期は Django 標準 `User` の `username` と `email` を利用する
- `portfolio.Tag`、`portfolio.Category`
  - 検索、絞り込み、分類が初期範囲に入った場合に追加する
- `portfolio.PortfolioFile`
  - 複数ファイル添付が必要になった場合に追加する

## URL とビューの責務分担

### プロジェクト URL 接点候補

- `config/urls.py`
  - `accounts/` を `apps.accounts.urls` へ委譲
  - `portfolio/` を `apps.portfolio.urls` へ委譲
  - `ai/` を `apps.ai_assist.urls` へ委譲
  - ルート `/` は投稿一覧へリダイレクトまたは投稿一覧を直接表示する候補
  - `dashboard/` は builder-admin の担当として `apps.dashboard.urls` へ委譲予定

### `apps/accounts/urls.py`

- `signup/`
  - 新規登録画面、登録処理
  - ビュー候補: `SignupView`
- `login/`
  - Django 標準 `LoginView` を利用する候補
- `logout/`
  - Django 標準 `LogoutView` を利用する候補

### `apps/portfolio/urls.py`

- `/` または `posts/`
  - 投稿一覧
  - ビュー候補: `PostListView`
- `posts/<int:pk>/`
  - 投稿詳細
  - ビュー候補: `PostDetailView`
- `posts/create/`
  - 投稿作成
  - ビュー候補: `PostCreateView`
  - ログイン必須
- `posts/<int:pk>/edit/`
  - 投稿編集
  - ビュー候補: `PostUpdateView`
  - 投稿者本人または管理権限のみ許可
- `posts/<int:pk>/delete/`
  - 投稿削除確認、削除処理
  - ビュー候補: `PostDeleteView`
  - 投稿者本人または管理権限のみ許可

### `apps/ai_assist/urls.py`

- `generate/`
  - 投稿本文生成
  - 入力: タイトル、補足情報、任意の既存本文
  - 出力: 生成文、エラー
- `review/`
  - 投稿本文添削
  - 入力: 既存本文、任意の改善観点
  - 出力: 添削後本文、改善コメント、エラー
- `posts/<int:post_pk>/generate/`
  - 投稿に紐づく生成が必要になった場合の候補
- `posts/<int:post_pk>/review/`
  - 投稿に紐づく添削が必要になった場合の候補

## AI 機能の入出力仮定義

### 投稿文生成

- 入力:
  - `title`
  - `description_seed`
  - `target_reader`
  - `tone`
- 出力:
  - `generated_text`
  - `warnings`
  - `error_message`
- 仮方針:
  - 投稿保存前にも使えるよう、必ずしも `Post` に依存しない形にする
  - 実行ユーザーはログイン済みを前提にする

### 投稿文添削

- 入力:
  - `text`
  - `goal`
  - `post_id`
- 出力:
  - `revised_text`
  - `feedback`
  - `error_message`
- 仮方針:
  - 投稿詳細または投稿編集画面から呼ばれる想定
  - AI の結果を自動で投稿へ上書きせず、画面側で確認して反映する

## `config/settings/base.py` の変更候補

- `INSTALLED_APPS` に次を追加する
  - `apps.accounts`
  - `apps.portfolio`
  - `apps.ai_assist`
  - `apps.dashboard`
- テンプレート探索で `templates/` を参照する
- 静的ファイル設定で `static/` を参照する
- 開発用アップロード保存先を設定する
  - `MEDIA_URL`
  - `MEDIA_ROOT`
- 認証遷移先を設定する
  - `LOGIN_URL`
  - `LOGIN_REDIRECT_URL`
  - `LOGOUT_REDIRECT_URL`
- AI 接続用設定候補を環境変数から読む
  - API キー
  - モデル名
  - タイムアウト

## `config/urls.py` の変更候補

- `include()` を使ってアプリ URL へ委譲する
- 開発時のみ `MEDIA_URL` を配信する設定を追加する
- ルート URL の扱いを決める
  - 候補1: `/` を `portfolio:post_list` へリダイレクト
  - 候補2: `/` で投稿一覧を直接表示

## 要確認・保留

- 未ログイン閲覧者が投稿一覧、詳細を見られるか
- `is_public=False` の投稿を管理者がどの画面で確認するか
- 作品ファイルは画像、PDF、URL のどこまでを初期対応に含めるか
- AI API、モデル、認証方法を何にするか
- AI 実行 URL はフォーム送信型にするか、JavaScript から呼ぶ JSON 型にするか
- `config/settings/base.py` と `config/urls.py` の主担当、変更許可
- `dashboard` 側の削除操作を `portfolio.PostDeleteView` と共有するか、管理専用ビューに分けるか

## 2026-05-07 認証と投稿 CRUD の最小骨組み

- Django プロジェクトの最小構成を追加
  - `manage.py`
  - `config/settings/base.py`
  - `config/settings/local.py`
  - `config/urls.py`
  - `config/asgi.py`
  - `config/wsgi.py`
- `apps/accounts/` を追加
  - `SignupForm`
  - `SignupView`
  - `signup/` `login/` `logout/` の URL
  - ログイン、ログアウトは Django 標準 view を利用
- `apps/portfolio/` を追加
  - `Post` モデル
  - `PostForm`
  - 投稿一覧、詳細、作成、編集、削除の class-based view
  - 投稿作成、編集、削除はログイン必須
  - 編集、削除は投稿者本人または `is_staff` のみ許可
  - 一覧は公開投稿を基本にし、ログイン中は自分の非公開投稿も表示
- `apps/ai_assist/` を最小スタブとして追加
  - `AiAssistLog` モデル
  - `generate/` `review/` の JSON 応答 view
  - 実 API 接続は未実装で、後続接続用のサービス層だけ用意
- `portfolio` と `ai_assist` の initial migration を生成
- `python3 manage.py check` は成功
- `python3 manage.py migrate` は成功

## 実装時の判断

- Pillow が未導入だったため、初期骨組みでは `Post.image` を `ImageField` ではなく `FileField` にした
- テンプレートは frontend の主担当範囲なので、今回の backend 作業では作成していない
- `config/settings/base.py` と `config/urls.py` は接点ファイルだが、Django 起動に必要な最小接続として編集した

## 2026-05-07 dashboard 接続準備、権限制御、AI 入出力仕様固定

- frontend と admin が再利用する前提で `apps/portfolio/permissions.py` を追加
  - `can_use_dashboard(user)`: `is_authenticated` かつ `is_staff`
  - `can_view_post(user, post)`: 公開投稿、本人投稿、staff 投稿確認を許可
  - `can_create_post(user)`: ログイン済みユーザーを許可
  - `can_edit_post(user, post)`: 投稿者本人または staff を許可
  - `can_delete_post(user, post)`: 初期は編集権限と同じ
- admin が投稿一覧や詳細で再利用できるよう `apps/portfolio/selectors.py` を追加
  - `posts_visible_to(user)`: 公開画面向けの投稿取得
  - `posts_for_dashboard(user)`: staff のみ全投稿を取得
- `apps/portfolio/views.py` は上記 permission / selector を使う形に変更
- `apps/dashboard/views.py` は既存の dashboard 実装を尊重し、staff 判定と投稿取得を backend 共通層へ接続
- `apps.dashboard` を `INSTALLED_APPS` に追加し、`dashboard/` を `config/urls.py` に接続
- `apps/ai_assist/forms.py` を追加し、AI 入力をフォームで検証
- `apps/ai_assist/contracts.py` を追加し、AI JSON レスポンスの形を固定

### AI 入出力仕様

- 共通レスポンス:
  - 成功: `{"ok": true, "mode": "...", "result": {...}, "errors": {}, "log_id": 1}`
  - 失敗: `{"ok": false, "mode": "...", "result": {}, "errors": {...}}`
- `POST /ai/generate/`
  - 入力:
    - `title`: 必須
    - `description_seed`: 任意
    - `target_reader`: 任意
    - `tone`: 任意
    - `post_id`: 任意
  - 出力:
    - `result.generated_text`
    - `result.warnings`
- `POST /ai/review/`
  - 入力:
    - `text`: 必須
    - `goal`: 任意
    - `post_id`: 任意
  - 出力:
    - `result.revised_text`
    - `result.feedback`
- 入力は通常の form POST と `application/json` の両方を受ける
- `post_id` が渡された場合は、現在ユーザーが閲覧できる投稿だけを AI 実行対象にする
- AI 実行結果は `AiAssistLog` に保存する

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- Django test client で `/ai/generate/` と `/ai/review/` の JSON 応答を確認
- `can_use_dashboard()` は一般ユーザー `False`、staff `True` を確認

### 残る接点

- dashboard の HTML テンプレートは builder-admin の担当範囲
- AI API の実接続、モデル名、API キー管理は未確定

## 2026-05-07 frontend/admin 向け接点契約の固定

### URL 名

frontend が使う URL 名:

- `accounts:signup` -> `/accounts/signup/`
- `accounts:login` -> `/accounts/login/`
- `accounts:logout` -> `/accounts/logout/`
- `portfolio:post_list` -> `/portfolio/`
- `portfolio:post_create` -> `/portfolio/posts/create/`
- `portfolio:post_detail` -> `/portfolio/posts/<pk>/`
- `portfolio:post_edit` -> `/portfolio/posts/<pk>/edit/`
- `portfolio:post_delete` -> `/portfolio/posts/<pk>/delete/`
- `ai_assist:generate` -> `/ai/generate/`
- `ai_assist:review` -> `/ai/review/`

admin が使う URL 名:

- `dashboard:index` -> `/dashboard/`
- `dashboard:user_list` -> `/dashboard/users/`
- `dashboard:user_detail` -> `/dashboard/users/<pk>/`
- `dashboard:post_list` -> `/dashboard/posts/`
- `dashboard:post_detail` -> `/dashboard/posts/<pk>/`
- `dashboard:post_delete` -> `/dashboard/posts/<pk>/delete/`

### frontend context 名

- `portfolio:post_list`
  - `posts`: 投稿一覧
  - `page_obj`: ページネーション
  - `paginator`: ページネーション本体
  - `is_paginated`: ページ分割有無
- `portfolio:post_detail`
  - `post`: 対象投稿
  - `can_edit`: 編集可否
  - `can_delete`: 削除可否
  - `ai_generate_url`: AI 生成 URL
  - `ai_review_url`: AI 添削 URL
- `portfolio:post_create`
  - `form`: 投稿フォーム
  - `form_mode`: `create`
  - `ai_generate_url`: AI 生成 URL
  - `ai_review_url`: AI 添削 URL
- `portfolio:post_edit`
  - `form`: 投稿フォーム
  - `post`: 対象投稿
  - `form_mode`: `edit`
  - `ai_generate_url`: AI 生成 URL
  - `ai_review_url`: AI 添削 URL
- `portfolio:post_delete`
  - `post`: 対象投稿
- `accounts:signup`
  - `form`: 登録フォーム
- `accounts:login`
  - `form`: ログインフォーム
  - `next`: ログイン後遷移先

### admin context 名

- `dashboard:index`
  - `user_count`: ユーザー数
  - `post_count`: 投稿数
  - `public_post_count`: 公開投稿数
  - `private_post_count`: 非公開投稿数
  - `recent_posts`: 最新投稿
- `dashboard:user_list`
  - `users`: ユーザー一覧
  - `page_obj`: ページネーション
  - `paginator`: ページネーション本体
  - `is_paginated`: ページ分割有無
- `dashboard:user_detail`
  - `target_user`: 対象ユーザー
  - `posts`: 対象ユーザーの投稿一覧
- `dashboard:post_list`
  - `posts`: 投稿一覧
  - `visibility`: 絞り込み値。空文字、`public`、`private`
  - `query`: 検索文字列
  - `page_obj`: ページネーション
  - `paginator`: ページネーション本体
  - `is_paginated`: ページ分割有無
- `dashboard:post_detail`
  - `post`: 対象投稿
- `dashboard:post_delete`
  - `post`: 対象投稿

### AI 応答形式

- `POST /ai/generate/`
  - URL 名: `ai_assist:generate`
  - 入力:
    - `title`: 必須
    - `description_seed`: 任意
    - `target_reader`: 任意
    - `tone`: 任意
    - `post_id`: 任意
  - 成功時:
    - `ok`: `true`
    - `mode`: `generate`
    - `result.generated_text`: 生成文
    - `result.warnings`: 警告配列
    - `errors`: 空 object
    - `log_id`: AI 実行ログ ID
- `POST /ai/review/`
  - URL 名: `ai_assist:review`
  - 入力:
    - `text`: 必須
    - `goal`: 任意
    - `post_id`: 任意
  - 成功時:
    - `ok`: `true`
    - `mode`: `review`
    - `result.revised_text`: 添削後本文
    - `result.feedback`: 添削コメント
    - `errors`: 空 object
    - `log_id`: AI 実行ログ ID
- 失敗時の共通形式:
  - `ok`: `false`
  - `mode`: `generate` または `review`
  - `result`: 空 object
  - `errors`: field 名ごとのメッセージ配列
  - `log_id`: `null`
- 入力は form POST と `application/json` の両方を受ける

### dashboard 接続条件

- `dashboard/` は `config/urls.py` で `apps.dashboard.urls` に接続済み
- `apps.dashboard` は `INSTALLED_APPS` に登録済み
- dashboard に入れる条件は `apps.portfolio.permissions.can_use_dashboard(user)` に固定
- 現時点の条件:
  - `user.is_authenticated == True`
  - `user.is_staff == True`
- dashboard の投稿取得は `apps.portfolio.selectors.posts_for_dashboard(user)` を使う
- staff ではないユーザーは dashboard view に入れない

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- URL 名は `reverse()` で全件解決できることを確認

## 2026-05-07 画像作品 / アプリ作品の2系統化

### 判断

- `ROOT.md` と `BRANCH_START.md` の「画像作品」と「アプリ作品」の2系統前提に合わせ、`Post` に作品種別を持たせる
- 作品種別は `Post.work_type` として固定する
  - `image`: 画像作品
  - `app`: アプリ作品
- `image`、`file`、`external_url` の組み合わせだけで種別を推測しない
  - 理由: frontend の表示分岐、admin の絞り込み、AI の生成文方針で明示的な種別が必要になるため
- `file` は初期実装では補助添付として扱い、作品種別の必須判定には使わない
  - 理由: 画像作品でも補足資料を添付する可能性があり、アプリ作品でも資料添付があり得るため

### Post モデル

- 追加フィールド:
  - `work_type`: `CharField`
  - choices: `image` / `app`
  - default: `image`
- バリデーション:
  - `work_type == image` の場合、`image` を必須にする
  - `work_type == app` の場合、`external_url` を必須にする
- 既存フィールドの扱い:
  - `image`: 画像作品では必須。アプリ作品では任意のサムネイルとして利用可能
  - `file`: 両種別で任意の補助ファイル
  - `external_url`: アプリ作品では必須。画像作品では任意の参考 URL

### PostForm

- frontend が表示するフィールド順:
  - `work_type`
  - `title`
  - `description`
  - `image`
  - `file`
  - `external_url`
  - `is_public`
- `Post.clean()` で種別ごとの必須条件を検証するため、ModelForm でも同じ条件が適用される
- エラー field:
  - 画像作品で `image` が空: `image`
  - アプリ作品で `external_url` が空: `external_url`

### frontend が使う context 名

- `portfolio:post_list`
  - `posts`: 投稿一覧
  - `work_type`: 現在の作品種別フィルタ。空文字、`image`、`app`
  - `work_type_choices`: `Post.WorkType.choices`
  - `page_obj`
  - `paginator`
  - `is_paginated`
- `portfolio:post_detail`
  - `post`: 対象投稿
  - `can_edit`: 編集可否
  - `can_delete`: 削除可否
  - `ai_generate_url`: AI 生成 URL
  - `ai_review_url`: AI 添削 URL
  - `work_type_choices`: `Post.WorkType.choices`
- `portfolio:post_create`
  - `form`: 投稿フォーム
  - `form_mode`: `create`
  - `ai_generate_url`: AI 生成 URL
  - `ai_review_url`: AI 添削 URL
  - `work_type_choices`: `Post.WorkType.choices`
- `portfolio:post_edit`
  - `form`: 投稿フォーム
  - `post`: 対象投稿
  - `form_mode`: `edit`
  - `ai_generate_url`: AI 生成 URL
  - `ai_review_url`: AI 添削 URL
  - `work_type_choices`: `Post.WorkType.choices`

### admin が使う context 名

- `dashboard:index`
  - `user_count`
  - `post_count`
  - `public_post_count`
  - `private_post_count`
  - `image_post_count`
  - `app_post_count`
  - `recent_posts`
  - `work_type_choices`
- `dashboard:post_list`
  - `posts`
  - `visibility`: 空文字、`public`、`private`
  - `work_type`: 空文字、`image`、`app`
  - `work_type_choices`
  - `query`
  - `page_obj`
  - `paginator`
  - `is_paginated`
- `dashboard:user_detail`
  - `target_user`
  - `posts`
- `dashboard:post_detail`
  - `post`
- `dashboard:post_delete`
  - `post`

### URL 名

- frontend URL 名は変更しない
  - `accounts:signup`
  - `accounts:login`
  - `accounts:logout`
  - `portfolio:post_list`
  - `portfolio:post_create`
  - `portfolio:post_detail`
  - `portfolio:post_edit`
  - `portfolio:post_delete`
  - `ai_assist:generate`
  - `ai_assist:review`
- admin URL 名は変更しない
  - `dashboard:index`
  - `dashboard:user_list`
  - `dashboard:user_detail`
  - `dashboard:post_list`
  - `dashboard:post_detail`
  - `dashboard:post_delete`
- 作品種別の切り替えは URL 名を増やさず、一覧の query parameter で扱う
  - frontend: `/portfolio/?work_type=image` または `/portfolio/?work_type=app`
  - admin: `/dashboard/posts/?work_type=image` または `/dashboard/posts/?work_type=app`

### AI 応答形式

- 共通形式は維持する
  - `ok`
  - `mode`
  - `result`
  - `errors`
  - `log_id`
- `POST /ai/generate/`
  - 追加入力:
    - `work_type`: 任意。`image` または `app`
  - 入力一覧:
    - `work_type`
    - `title`
    - `description_seed`
    - `target_reader`
    - `tone`
    - `post_id`
  - 出力:
    - `result.generated_text`
    - `result.warnings`
- `POST /ai/review/`
  - 入力と出力は変更しない
  - 入力:
    - `text`
    - `goal`
    - `post_id`
  - 出力:
    - `result.revised_text`
    - `result.feedback`
- `post_id` が渡され、`work_type` が空の場合は、対象投稿の `work_type` を AI 生成側で利用する

### dashboard 接続条件

- 接続条件は変更しない
  - `can_use_dashboard(user)` が `True`
  - 現時点では `user.is_authenticated` かつ `user.is_staff`
- dashboard の投稿取得は引き続き `posts_for_dashboard(user)` を使う
- dashboard 投稿一覧は `visibility` と `work_type` の両方で絞り込み可能にする

### 実装ファイル

- `apps/portfolio/models.py`
- `apps/portfolio/forms.py`
- `apps/portfolio/views.py`
- `apps/dashboard/views.py`
- `apps/ai_assist/forms.py`
- `apps/ai_assist/contracts.py`
- `apps/ai_assist/views.py`
- `apps/ai_assist/services.py`
- `apps/portfolio/migrations/0002_post_work_type.py`

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations portfolio` は成功
- `python3 manage.py migrate` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- 画像作品で `image` が空の場合、`image` field error になることを確認
- アプリ作品で `external_url` が空の場合、`external_url` field error になることを確認
- 画像作品で `image` がある場合、フォームが有効になることを確認
- アプリ作品で `external_url` がある場合、フォームが有効になることを確認
- AI 生成に `work_type=app` を渡しても固定形式で応答することを確認
- URL 名は既存 16 件が `reverse()` で解決できることを確認

## 2026-05-07 tester 指摘対応: `work_type` を作品種別の唯一基準にする

### 背景

- `ROOT.md` ではポートフォリオ成果物を「画像作品」と「アプリ作品」の2系統として扱う
- tester から、一覧の種別表示が `image` / `file` / `external_url` の有無にも依存しているように見え、データ不整合時の表示ルール確認が必要という指摘があった
- backend 方針として、作品種別の判定は `Post.work_type` のみを唯一の基準にする

### 固定ルール

- 作品種別:
  - `Post.work_type == image`: 画像作品
  - `Post.work_type == app`: アプリ作品
- 公開画面と管理画面は、作品種別の表示・分岐・絞り込みで `image` / `file` / `external_url` の有無を基準にしない
- `image` / `file` / `external_url` は、種別判定ではなく表示する素材やリンクの有無として扱う
- 不整合データがあっても、表示上の作品種別は `work_type` を優先する

### バリデーション方針

- `Post.clean()` を種別ごとの必須条件の中心にする
- `work_type=image`
  - `image` 必須
  - `external_url` 任意
  - `file` 任意
- `work_type=app`
  - `external_url` 必須
  - `image` 任意。スクリーンショットやサムネイルとして扱う
  - `file` 任意。提出物や補助資料として扱う
- `PostForm` は ModelForm のため、`Post.clean()` の条件に従う
- 画面側は field error をそのまま表示すればよい
  - 画像作品で画像がない場合: `image`
  - アプリ作品でURLがない場合: `external_url`

### selector 整理方針

- `apps/portfolio/selectors.py` に `work_type` 関連の判定を集める
- 追加、固定した selector:
  - `is_valid_work_type(work_type)`: `image` / `app` だけを有効扱いにする
  - `filter_by_work_type(queryset, work_type)`: 有効な `work_type` の場合だけ絞り込む
  - `public_posts_for_company_viewer()`: 企業閲覧者向けに公開投稿だけ返す
  - `posts_visible_to(user)`: 公開画面の表示範囲を返す
  - `posts_for_dashboard(user)`: staff 管理画面の表示範囲を返す
- 公開画面と管理画面の一覧は `filter_by_work_type()` を使う
- 今後 frontend/admin が種別で絞り込む場合は、独自に `image` / `file` / `external_url` を見ず `work_type` query parameter を使う

### frontend context 名

- 公開一覧 `portfolio:post_list`
  - `posts`
  - `work_type`: 現在の絞り込み値。空文字、`image`、`app`
  - `work_type_choices`
  - `work_type_image`: `image`
  - `work_type_app`: `app`
  - `page_obj`
  - `paginator`
  - `is_paginated`
- 公開詳細 `portfolio:post_detail`
  - `post`
  - `can_edit`
  - `can_delete`
  - `ai_generate_url`
  - `ai_review_url`
  - `work_type_choices`
  - `work_type_image`
  - `work_type_app`
- 投稿作成、編集 `portfolio:post_create` / `portfolio:post_edit`
  - `form`
  - `form_mode`: `create` または `edit`
  - `ai_generate_url`
  - `ai_review_url`
  - `work_type_choices`
  - `work_type_image`
  - `work_type_app`
- frontend の表示分岐例:
  - 画像作品: `post.work_type == work_type_image`
  - アプリ作品: `post.work_type == work_type_app`

### admin context 名

- 管理トップ `dashboard:index`
  - `image_post_count`
  - `app_post_count`
  - `work_type_choices`
  - `work_type_image`
  - `work_type_app`
- 管理投稿一覧 `dashboard:post_list`
  - `posts`
  - `visibility`
  - `work_type`
  - `work_type_choices`
  - `work_type_image`
  - `work_type_app`
  - `query`
  - `page_obj`
  - `paginator`
  - `is_paginated`
- admin の表示分岐と絞り込みも `work_type` を基準にする

### 投稿フォームの日本語ラベル

- `work_type`: 作品種別
- `title`: 作品タイトル
- `description`: 作品説明
- `image`: 代表画像
- `file`: 補助ファイル
- `external_url`: 公開URL・デモURL
- `is_public`: 企業閲覧者へ公開する

### 投稿フォームの help text

- `work_type`: 画像作品かアプリ作品を選んでください。画面表示と必須項目はこの種別を基準にします。
- `title`: 一覧と詳細で表示される作品名です。
- `description`: 企業閲覧者に伝えたい制作意図、工夫点、使用技術などを書いてください。
- `image`: 画像作品では必須です。アプリ作品では任意のサムネイルとして使えます。
- `file`: 補足資料や提出ファイルがある場合だけ添付してください。
- `external_url`: アプリ作品では必須です。公開中のアプリ、デモ、リポジトリなどのURLを入力してください。
- `is_public`: オンにすると未ログインの企業閲覧者にも表示されます。

### 企業閲覧者の公開範囲ルール

- 企業閲覧者は現時点では未ログイン閲覧者として扱う
- 企業閲覧者が見られる投稿:
  - `is_public=True` の投稿のみ
- 企業閲覧者が見られない投稿:
  - `is_public=False` の投稿
  - 生徒本人だけの下書き、非公開提出
- 企業閲覧者ができない操作:
  - 投稿作成
  - 投稿編集
  - 投稿削除
  - dashboard 閲覧
  - AI 生成、添削の実行
- 生徒ログイン時:
  - 公開投稿
  - 自分の非公開投稿
- staff ログイン時:
  - dashboard から全投稿を閲覧可能

### 実装更新

- `PostForm` に日本語 `labels` と `help_texts` を追加
- `selectors.py` に `work_type` 絞り込みと企業閲覧者向け公開投稿 selector を追加
- `PostListView` と `DashboardPostListView` は `filter_by_work_type()` を利用
- frontend/admin がテンプレートで使えるよう `work_type_image` と `work_type_app` を context に追加

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- `PostForm` の日本語ラベルと help text が取得できることを確認
- 未ログイン企業閲覧者相当の selector が `is_public=True` の投稿だけ返すことを確認
- `filter_by_work_type()` が `work_type=image` / `work_type=app` を基準に絞り込むことを確認

## 2026-05-07 AI 機能の一時停止整理

### 判断

- 現在の要件では、AI 生成・添削・評価は当面の実装対象から外す
- `apps/ai_assist/` は削除しない
  - 理由: モデル、migration、スタブ service、request/response contract は将来再開時の土台として残せるため
- 公開画面と投稿導線からは AI 依存を外す
  - 投稿詳細、投稿作成、投稿編集が AI URL を必須 context として持つ状態をやめる
- AI 評価は未実装のまま残さず、公開機能としては扱わない

### URL 方針

- `config/settings/base.py`
  - `AI_ASSIST_ENABLED = False` を追加
- `config/urls.py`
  - `AI_ASSIST_ENABLED` が `True` の場合だけ `path("ai/", include("apps.ai_assist.urls"))` を接続する
- 現時点では次の URL は公開されない
  - `/ai/generate/`
  - `/ai/review/`
- 現時点では次の URL 名も公開側では解決しない
  - `ai_assist:generate`
  - `ai_assist:review`
- 将来再開する場合:
  - `AI_ASSIST_ENABLED = True` にする
  - frontend 側で AI UI を再表示する
  - 必要に応じて本接続用 service に差し替える

### view 方針

- `apps/ai_assist/views.py`
  - `GeneratePostTextView`
  - `ReviewPostTextView`
- 上記 view は残す
- ただし `AI_ASSIST_ENABLED=False` の場合は `Http404` にする
- これにより、誤って URL 接続された場合でも公開機能として動かない
- AI 評価 view は現時点では作らない

### context 方針

- `PostDetailView`
- `PostCreateView`
- `PostUpdateView`

上記の投稿系 view では次を渡す:

- `ai_assist_enabled`: `False`
- `ai_generate_url`: `None`
- `ai_review_url`: `None`

frontend 側の扱い:

- `ai_assist_enabled` が `False` の場合、AI 生成・添削 UI を表示しない
- `ai_generate_url` / `ai_review_url` を直接必須前提にしない
- 投稿フォーム、投稿詳細の通常導線は AI なしで成立させる

### apps/ai_assist の残し方

- 残すもの:
  - `apps/ai_assist/models.py`
  - `apps/ai_assist/forms.py`
  - `apps/ai_assist/contracts.py`
  - `apps/ai_assist/services.py`
  - `apps/ai_assist/views.py`
  - `apps/ai_assist/urls.py`
  - `apps/ai_assist/migrations/`
- 残す理由:
  - 将来、AI 生成・添削を再開するときに request / response の再設計を最小化できる
  - `AiAssistLog` の履歴設計を再利用できる
  - UI から再接続する URL 名を復活させやすい
- 現時点では使わないもの:
  - AI 生成エンドポイント
  - AI 添削エンドポイント
  - AI 評価機能
  - 投稿画面内 AI UI

### backend 側の調整結果

- `AI_ASSIST_ENABLED = False` を設定
- `config/urls.py` で AI URL 接続を設定フラグ配下に移動
- 投稿系 context から AI URL 依存を外し、無効状態を表す `ai_assist_enabled` を追加
- AI view 側にも無効時 `Http404` を追加

### frontend / admin への申し送り

- frontend:
  - 投稿フォームと投稿詳細から AI UI を非表示にする
  - `ai_assist_enabled` を表示条件に使う
  - `ai_generate_url` / `ai_review_url` が `None` でも通常導線が壊れないようにする
- admin:
  - 管理画面に AI 評価、AI 添削結果、AI 実行履歴への導線を追加しない
  - 投稿確認、ユーザー確認、削除導線を優先する
- tester:
  - 今後の確認では `/ai/generate/` `/ai/review/` の成功を期待しない
  - 投稿 CRUD、作品種別、公開範囲、dashboard を主確認対象にする

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- `/ai/generate/` が `404` になることを確認
- `ai_assist` namespace が URL resolver に公開されていないことを確認

## 2026-05-07 アプリ作品の登録要件見直し

### 背景

- これまで `work_type=app` の投稿は `external_url` を必須にしていた
- 今回の要件では、公開URLやデモURLがないアプリ作品でも、提出ファイルのみで登録できる必要がある
- そのため、アプリ作品の登録条件を `external_url` 必須から `external_url` または `file` のどちらか必須へ変更する

### 修正方針

- `Post.work_type` は引き続き作品種別の唯一基準とする
- `work_type=image`
  - `image` 必須
  - `file` 任意
  - `external_url` 任意
- `work_type=app`
  - `external_url` または `file` のどちらかがあれば登録可能
  - `external_url` と `file` が両方未入力の場合だけエラー
  - `image` は任意のサムネイルとして扱う
- エラーは `external_url` と `file` の両方に付ける
  - 理由: どちらか一方を入力すれば解消できる条件であることをフォーム上で伝えやすくするため

### 実装内容

- `apps/portfolio/models.py`
  - `Post.clean()` を変更
  - `work_type=app` で `external_url` と `file` が両方空の場合のみ `ValidationError`
- `apps/portfolio/forms.py`
  - `file` の help text を更新
  - `external_url` の help text を更新

### 影響範囲

- DB スキーマ変更はない
  - migration 追加不要
- 投稿作成、投稿編集:
  - アプリ作品は URL のみで保存可能
  - アプリ作品は file のみで保存可能
  - アプリ作品で URL も file もない場合は保存不可
- 公開画面:
  - `work_type=app` を基準にアプリ作品として表示する方針は変えない
  - URL がないアプリ作品では、frontend 側は提出ファイル導線を主に表示する必要がある
- 管理画面:
  - `work_type=app` を基準にアプリ作品として扱う方針は変えない
  - URL がなく file のみのアプリ作品も投稿確認対象に含める
- selector:
  - `work_type` 基準の絞り込み方針に変更なし
- AI:
  - AI 機能は一時停止中のため影響なし

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- アプリ作品で `external_url` と `file` が両方ない場合、`external_url` と `file` に field error が出ることを確認
- アプリ作品で `external_url` のみある場合、フォームが有効になることを確認
- アプリ作品で `file` のみある場合、フォームが有効になることを確認
- 投稿フォームの `file` / `external_url` help text が新ルールに合っていることを確認

## 2026-05-07 AI 支援機能の公開導線切り離し

### 判断

- AI 支援機能は今回の実装対象から外す
- `apps/ai_assist/` は削除しない
  - 将来拡張用の未使用機能として残す
  - 既存 migration と `AiAssistLog` は残す
  - request / response contract、forms、services、views、urls は再開時の土台として残す
- 現在の公開画面、投稿作成、投稿編集、投稿詳細から AI への依存は外す
- AI 生成、添削、評価は現時点の公開機能として扱わない

### URL

- `config/settings/base.py`
  - `AI_ASSIST_ENABLED = False`
- `config/urls.py`
  - `AI_ASSIST_ENABLED=True` の場合だけ `ai/` を `apps.ai_assist.urls` に接続する
- 現在公開しない URL:
  - `/ai/generate/`
  - `/ai/review/`
- 現在公開しない URL namespace:
  - `ai_assist`
- 将来再開する場合:
  - `AI_ASSIST_ENABLED=True` にする
  - frontend 側で AI UI を再表示する
  - 必要に応じて `apps/ai_assist/services.py` を本接続へ差し替える

### view / context

- `PostDetailView`
- `PostCreateView`
- `PostUpdateView`

上記から AI 関連 context を削除した:

- `ai_assist_enabled`
- `ai_generate_url`
- `ai_review_url`

投稿 CRUD が依存する context は AI なしで成立する:

- `form`
- `form_mode`
- `post`
- `can_edit`
- `can_delete`
- `work_type_choices`
- `work_type_image`
- `work_type_app`

### 公開テンプレート

- `templates/portfolio/post_form.html`
  - AI 支援パネルを削除
  - `data-ai-post-generate`
  - `data-ai-post-review`
  - `ai_generate_url`
  - `ai_review_url`
  への依存を削除
- `templates/portfolio/post_detail.html`
  - AI 支援セクションを削除
  - `data-ai-form`
  - `data-ai-endpoint`
  - `ai_generate_url`
  - `ai_review_url`
  への依存を削除

### apps/ai_assist の残し方

- 残す:
  - `apps/ai_assist/models.py`
  - `apps/ai_assist/forms.py`
  - `apps/ai_assist/contracts.py`
  - `apps/ai_assist/services.py`
  - `apps/ai_assist/views.py`
  - `apps/ai_assist/urls.py`
  - `apps/ai_assist/migrations/`
- 現在使わない:
  - AI 生成 view
  - AI 添削 view
  - AI 評価機能
  - 公開画面の AI UI
- 安全策:
  - `apps/ai_assist/views.py` は `AI_ASSIST_ENABLED=False` の場合 `Http404` を返す

### 影響範囲

- 投稿一覧:
  - 影響なし
- 投稿詳細:
  - AI 支援欄が表示されなくなる
  - 作品閲覧、編集、削除導線は維持
- 投稿作成、投稿編集:
  - AI 生成、添削ボタンが表示されなくなる
  - 通常の投稿保存は維持
- dashboard:
  - 影響なし
  - AI 評価、AI 添削結果、AI 履歴導線は追加しない
- DB:
  - スキーマ変更なし
  - migration 追加不要
- frontend:
  - AI 関連 JavaScript が残っていても、対象 DOM がないため公開導線では動かない
  - 今後整理するなら `static/js/` の AI ハンドラ削除または無効化を検討

### 確認結果

- `python3 manage.py check` は成功
- `python3 manage.py makemigrations --check --dry-run` は成功
- `/ai/generate/` は `404`
- URL resolver に `ai_assist` namespace が公開されていないことを確認
- `PostCreateView` の context に `ai_` prefix の key がないことを確認
- `templates/` と `apps/portfolio/` と `config/` に公開導線向け AI context / endpoint 参照が残っていないことを確認
