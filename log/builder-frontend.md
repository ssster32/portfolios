# builder-frontend log

## Status

- 初期整理済み

## 事前メモ

- `docs/project/ROOT.md` の `branch / builder-frontend` を確認する
- 投稿 UI、認証 UI、共通レイアウトが担当候補
- 共通テンプレート変更は主担当定義後に行う

## 2026-05-07 初期整理

- `docs/project/ROOT.md` と `docs/project/BRANCH_START.md` を確認
- builder-frontend の担当は公開向け画面、フォーム、レイアウト、操作導線
- 主担当範囲は `templates/accounts/` `templates/portfolio/` `static/css/` `static/js/`
- `templates/base.html` は接点ファイルのため、必要要素を整理するだけに留める
- 認証ロジック、DB モデル、AI 接続処理、管理者権限ロジックは担当外

## 公開画面一覧

### 認証画面

- 新規登録画面
  - 目的: 訓練生がアカウントを作成する
  - 主な要素: ユーザー名、メールアドレス、パスワード、確認用パスワード、登録ボタン、ログイン画面へのリンク
  - 想定テンプレート: `templates/accounts/signup.html`
- ログイン画面
  - 目的: 登録済みユーザーがログインする
  - 主な要素: ユーザー名またはメールアドレス、パスワード、ログインボタン、登録画面へのリンク
  - 想定テンプレート: `templates/accounts/login.html`
- ログアウト後画面
  - 目的: ログアウト完了を伝え、一覧またはログインへ戻す
  - 主な要素: 完了メッセージ、投稿一覧リンク、ログインリンク
  - 想定テンプレート: `templates/accounts/logout_done.html`

### 投稿画面

- 投稿一覧画面
  - 目的: 作品投稿を一覧で閲覧する
  - 主な要素: 投稿カード、検索または絞り込みの余地、ページネーション、新規投稿ボタン、詳細リンク
  - 想定テンプレート: `templates/portfolio/post_list.html`
- 投稿詳細画面
  - 目的: 作品の詳細と投稿文を閲覧する
  - 主な要素: タイトル、投稿者、作品画像または添付、説明文、作成日、更新日、編集ボタン、削除導線、AI 支援 UI の差し込み領域
  - 想定テンプレート: `templates/portfolio/post_detail.html`
- 投稿作成画面
  - 目的: 訓練生が作品投稿を作成する
  - 主な要素: タイトル、説明文、作品ファイル、公開状態、送信ボタン、AI 投稿文生成ボタンの差し込み余地
  - 想定テンプレート: `templates/portfolio/post_form.html`
- 投稿編集画面
  - 目的: 自分の投稿内容を更新する
  - 主な要素: 投稿作成画面と同じフォーム、更新ボタン、詳細へ戻るリンク、AI 添削 UI の差し込み余地
  - 想定テンプレート: `templates/portfolio/post_form.html`
- 投稿削除確認画面
  - 目的: 誤削除を防ぐ
  - 主な要素: 削除対象のタイトル、確認メッセージ、削除ボタン、キャンセルリンク
  - 想定テンプレート: `templates/portfolio/post_confirm_delete.html`

### 補助画面

- エラー表示またはフォームエラー表示
  - 目的: 入力不備、権限不足、対象なしをユーザーに伝える
  - 主な要素: Bootstrap alert、フォーム項目ごとのエラーメッセージ、戻り先リンク
  - 想定テンプレート: 個別テンプレート内で共通表示

## `base.html` に依存する共通レイアウト要素

- HTML の基本構造
- Bootstrap CSS / JavaScript の読み込み
- 共通 CSS `static/css/style.css` の読み込み
- 共通 JavaScript `static/js/main.js` の読み込み
- ページタイトル用 block
- 画面本文用 block
- ヘッダーまたはナビゲーション
  - 投稿一覧
  - 新規投稿
  - ログイン
  - 新規登録
  - ログアウト
- ログイン状態による表示切り替え
  - backend 側の `user.is_authenticated` を利用する想定
- メッセージ表示
  - Django messages を Bootstrap alert として表示する想定
- フッター
- CSRF token は各フォームテンプレートで出す想定

## 必要テンプレート一覧

- `templates/accounts/signup.html`
- `templates/accounts/login.html`
- `templates/accounts/logout_done.html`
- `templates/portfolio/post_list.html`
- `templates/portfolio/post_detail.html`
- `templates/portfolio/post_form.html`
- `templates/portfolio/post_confirm_delete.html`

## 必要な静的ファイル

- `static/css/style.css`
  - 公開画面の共通余白、投稿カード、フォーム、詳細画面、AI 支援領域の見た目
- `static/js/main.js`
  - 初期は最小限
  - 削除確認、フォーム補助、AI 支援 UI の表示切り替えが必要になった場合に使う

## backend に必要なデータ項目

### 認証画面

- 登録フォーム
  - `username`
  - `email`
  - `password1`
  - `password2`
  - field errors
  - non-field errors
- ログインフォーム
  - `username` または `email`
  - `password`
  - field errors
  - non-field errors
- ログイン状態
  - `user.is_authenticated`
  - 表示名として使う `user.username`

### 投稿一覧

- `posts`
  - `id` または `pk`
  - `title`
  - `author`
  - `summary` または `description` の短縮表示
  - `thumbnail` または代表画像
  - `created_at`
  - `updated_at`
  - `is_public`
- ページネーション情報
  - `page_obj`
  - `paginator`
  - `is_paginated`
- 新規投稿ボタン表示可否
  - ログイン済みかどうか

### 投稿詳細

- `post`
  - `id` または `pk`
  - `title`
  - `description`
  - `author`
  - `image` または `file`
  - `created_at`
  - `updated_at`
  - `is_public`
- 操作可否
  - 現在ユーザーが編集できるか
  - 現在ユーザーが削除できるか
- AI 支援 UI 用
  - AI 生成または添削の実行 URL
  - 生成結果または添削結果
  - AI エラー表示用メッセージ

### 投稿作成・編集

- `form`
  - `title`
  - `description`
  - `image` または `file`
  - `is_public`
  - field errors
  - non-field errors
- 画面モード
  - 作成か編集かを判定できる値
- 送信先 URL
- キャンセル先 URL

### 投稿削除確認

- `post`
  - `id` または `pk`
  - `title`
- 削除実行 URL
- キャンセル先 URL

## 要確認・保留

- 閲覧者が未ログインでも投稿一覧と詳細を見られるか
- 投稿の公開状態 `is_public` を初期実装に含めるか
- 作品ファイルを画像に限定するか、PDF や URL も許可するか
- 投稿一覧に検索、タグ、カテゴリを初期実装で含めるか
- AI 支援 UI を投稿詳細、投稿フォームのどちらに置くか
- `templates/base.html` の主担当と編集手順

## 2026-05-07 公開テンプレート実装開始

- `templates/base.html` を追加
  - Bootstrap と共通 CSS / JS を読み込む
  - 投稿一覧、新規投稿、ログイン、新規登録、ログアウトの共通ナビゲーションを配置
  - Django messages の表示領域を用意
- `templates/accounts/` に認証画面テンプレートを追加
  - `signup.html`
  - `login.html`
  - `logout_done.html`
- `templates/portfolio/` に公開投稿画面テンプレートを追加
  - `post_list.html`
  - `post_detail.html`
  - `post_form.html`
  - `post_confirm_delete.html`
- `static/css/style.css` を追加
  - Bootstrap 前提の余白、投稿カード、詳細、フォーム、AI 支援領域を定義
- `static/js/main.js` を追加
  - 削除確認など、公開画面で使う最小の JS 置き場として用意
- backend との接点として想定した URL 名
  - `accounts:signup`
  - `accounts:login`
  - `accounts:logout`
  - `portfolio:post_list`
  - `portfolio:post_detail`
  - `portfolio:post_create`
  - `portfolio:post_update`
  - `portfolio:post_delete`
- backend との接点として想定した主要 context
  - `posts`
  - `post`
  - `form`
  - `form_mode`
  - `cancel_url`
  - `can_edit`
  - `can_delete`
  - `ai_assist_url`
  - `ai_result`
  - `ai_error`

## 2026-05-07 URL / context 照合と AI UI 仕上げ

- 実装済み URL 名を確認し、公開テンプレートを調整
  - `portfolio:post_update` は未定義のため `portfolio:post_edit` に変更
  - `ai_assist:generate` と `ai_assist:review` を AI UI の送信先として使用
  - staff 用の入口として `dashboard:index` を共通ナビへ追加
- 実装済み context 名を確認
  - 一覧: `posts`
  - 詳細: `post`, `can_edit`
  - 作成 / 編集: `form`, `object`
  - `can_delete`, `form_mode`, `ai_assist_url`, `ai_result`, `ai_error`, `cancel_url` は現時点の backend からは渡っていない
- context の不足に合わせてテンプレート側を調整
  - 編集 / 削除ボタンは `can_edit` を基準に表示
  - 投稿フォームの作成 / 編集判定は `object` を使用
  - キャンセル先は `object` があれば詳細、なければ一覧へ戻す
- `PostForm` の実フィールドに合わせて、投稿フォームは `title`, `description`, `image`, `file`, `external_url`, `is_public` の表示を前提に確定
- AI UI を公開画面に実装
  - 投稿フォーム: 入力中の `title` と `description` を使って生成 / 添削
  - 投稿詳細: 表示中の `post.title`, `post.description`, `post.pk` を使って生成 / 添削
  - 成功時は `result.generated_text`, `result.revised_text`, `result.feedback`, `result.warnings` を表示
  - 投稿フォームでは AI 結果を `description` に反映できるボタンを表示
  - 失敗時は `errors` を alert 表示

## 2026-05-07 画像作品 / アプリ作品の公開画面整理

- `docs/project/ROOT.md` と `docs/project/BRANCH_START.md` を確認
- ROOT の仮置きに従い、ポートフォリオ投稿は「画像作品」と「アプリ作品」の 2 系統として公開画面を整理
- backend のモデルには現時点で作品種別フィールドがないため、frontend 側では既存フィールドから見せ方を判定する
  - 画像作品: `post.image` がある投稿
  - アプリ作品: `post.external_url` または `post.file` がある投稿
  - 両方ある場合: 画像プレビューとアプリ確認導線を両方表示する
  - どちらもない場合: `種別未設定` として表示する

### 一覧画面の見せ方

- 画像作品
  - カード上部に `post.image` を大きく表示
  - `画像作品` バッジを表示
  - 詳細画面へ進ませる
- アプリ作品
  - 画像がない場合は `APP` 表示のプレースホルダーを出す
  - `アプリ作品` バッジを表示
  - `external_url` があれば `アプリを開く` リンクを表示
  - `file` があれば `ファイル` リンクを表示
- 共通
  - タイトル、投稿者、説明文の短縮、作成日、詳細リンクを表示
  - 非公開投稿は `非公開` バッジを別表示

### 詳細画面の見せ方

- 画像作品
  - タイトル付近に `画像作品` バッジを表示
  - `post.image` を主プレビューとして表示
  - 作品説明と AI 支援 UI は共通で表示
- アプリ作品
  - タイトル付近に `アプリ作品` バッジを表示
  - `external_url` があれば `アプリを開く` ボタンを表示
  - `file` があれば `提出ファイルを開く` ボタンを表示
  - 作品説明と AI 支援 UI は共通で表示
- 両方ある投稿
  - 画像プレビューとアプリ作品パネルを両方表示

### 投稿フォームの見せ方

- 共通情報
  - `title`
  - `description`
- 画像作品欄
  - `image`
  - 見た目を主役にする作品向けとして説明を追加
- アプリ作品欄
  - `external_url`
  - `file`
  - 動作確認や成果物確認が主役の作品向けとして説明を追加
- 公開設定
  - `is_public`
- 現時点では backend に作品種別フィールドがないため、フォームを分けず 1 つの投稿フォーム内で「画像作品」「アプリ作品」の入力欄を分ける

### URL 名と template 参照名の照合

- 公開テンプレート内で参照している URL 名
  - `portfolio:post_list`: 実装あり
  - `portfolio:post_create`: 実装あり
  - `portfolio:post_detail`: 実装あり
  - `portfolio:post_edit`: 実装あり
  - `portfolio:post_delete`: 実装あり
  - `accounts:signup`: 実装あり
  - `accounts:login`: 実装あり
  - `accounts:logout`: 実装あり
  - `dashboard:index`: 実装あり
- AI UI の URL
  - backend が `ai_generate_url` と `ai_review_url` を context へ渡しているため、template 側もこの context 名を使用
  - 実体は `ai_assist:generate` と `ai_assist:review`
- 確認結果
  - `portfolio:post_update` 参照は残っていない
  - 現時点で公開テンプレートと実装済み URL 名のずれは見つからない

### context 名の照合

- 一覧画面
  - `posts`: `PostListView.context_object_name` と一致
  - `is_paginated`, `page_obj`: Django `ListView` 標準 context を使用
- 詳細画面
  - `post`: `PostDetailView.context_object_name` と一致
  - `can_edit`: backend から提供あり
  - `can_delete`: backend から提供あり
  - `ai_generate_url`: backend から提供あり
  - `ai_review_url`: backend から提供あり
- 投稿フォーム
  - `form`: Django `CreateView` / `UpdateView` 標準 context を使用
  - `object`: Django `UpdateView` 標準 context を使用し、編集判定に利用
  - `form_mode`: backend から提供あり。ただし表示判定は `object` を優先
  - `ai_generate_url`: backend から提供あり
  - `ai_review_url`: backend から提供あり
- 要 backend 相談
  - 将来的に `work_type` または `portfolio_type` のような作品種別フィールドを追加するか
  - 画像作品では `image` 必須、アプリ作品では `external_url` または `file` 必須にするか
  - アプリ作品で `file` と `external_url` のどちらを推奨入力にするか

## 2026-05-07 work_type 基準への公開画面整理

- `ROOT.md` と tester 指摘を確認
- backend 実装では `Post.work_type` が追加済み
  - `image`: 画像作品
  - `app`: アプリ作品
- これまでの公開画面は `image` / `external_url` / `file` の有無も種別判定に使っていたため、表示の主判断を `post.work_type` に寄せた

### tester 指摘への対応

- 指摘: 一覧の種別表示が `work_type` そのものではなく、画像 / URL / ファイルの有無にも依存しているように見える
  - 対応: 一覧カード、詳細バッジ、詳細のメイン表示を `post.work_type` 基準に変更
- 指摘: アプリ作品は導線はあるが、一覧や詳細だけでは稼働状態が見えにくい
  - 対応: アプリ作品カードに `デモURLあり` / `デモURL未設定` / `提出ファイルあり` を表示
  - 対応: 詳細画面にブラウザ風のプレビュー枠と確認ポイントを追加
- 指摘: ロール別入口が明確ではない
  - 対応: 未ログイン閲覧者、生徒、staff の入口表示を共通ヘッダーで整理
- 指摘: 投稿フォームの一部ラベルが英語
  - 対応: 投稿フォーム内の表示ラベルを日本語に整理

### 一覧画面

- `work_type_choices` を使って `すべて` / `画像作品` / `アプリ作品` のフィルタを表示
- 画像作品
  - `post.work_type == "image"` を基準に `画像作品` バッジを表示
  - `post.image` がある場合は画像サムネイルを表示
- アプリ作品
  - `post.work_type == "app"` を基準に `アプリ作品` バッジを表示
  - 画像の有無ではなく APP プレビューを表示
  - `external_url` があれば `デモURLあり` と `デモを開く`
  - `file` があれば `提出ファイルあり` と `ファイル`
- 未ログイン閲覧者向け
  - 空状態では「公開中の作品はまだありません」と表示し、公開作品はログインなしで閲覧できることを明記

### 詳細画面

- バッジと主表示を `post.work_type` 基準に変更
- 画像作品
  - `post.work_type == "image"` かつ `post.image` がある場合、画像プレビューを主役として表示
  - 画像未登録の場合は `画像未登録` を表示
- アプリ作品
  - `post.work_type == "app"` の場合、アプリ作品確認パネルを表示
  - `デモを開く` / `提出ファイルを開く` の導線を表示
  - 企業閲覧者が内容を把握しやすいよう、ブラウザ風プレビュー枠を追加
  - 確認ポイントとして、課題、主要機能、実物到達可否を表示
- AI 生成フォームには `work_type` を hidden で渡す

### 投稿フォーム

- `work_type` をフォーム冒頭の「作品種別」として表示
- 日本語ラベルに整理
  - `title`: 作品タイトル
  - `description`: 作品説明
  - `image`: 代表画像
  - `external_url`: 公開URL・デモURL
  - `file`: 提出ファイル
  - `is_public`: 公開する
- 作品種別に合わせて入力の意味が分かるよう説明文を追加
- JavaScript で現在の `work_type` に対応しない入力エリアを薄く表示
- AI 生成時に投稿フォームの `work_type` を JSON に含める

### ロール別入口

- 未ログイン閲覧者
  - ヘッダーで「企業閲覧者はログインなしで閲覧できます」と表示
  - `作品を見る` を主導線にする
  - ログイン導線は `生徒・学校ログイン`
  - 登録導線は `生徒登録`
- ログイン済み生徒
  - `生徒` バッジ、ユーザー名、`新規投稿`、ログアウトを表示
  - 管理画面リンクは表示しない
- staff
  - `学校管理者` バッジ、ユーザー名、`新規投稿`、`管理画面`、ログアウトを表示

### 残る確認点

- 企業閲覧者専用アカウントや専用入口を作るかは未確定
- アプリ作品の実画面スクリーンショットや埋め込みプレビューを別フィールドとして持つかは backend / rules 相談事項

## 2026-05-07 AI 支援 UI の対象外対応

- ユーザー指示により、AI 支援機能は今回の公開画面実装対象から外す
- 対象外にするのは公開 UI 上の AI 支援要素
  - AI ボタン
  - AI 結果表示欄
  - AI エラー表示欄
  - AI 生成 / 添削の入力欄
  - AI 前提の補助文言
- backend 側の `apps/ai_assist/` や `apps/portfolio/views.py` の AI context は builder-frontend の主担当外のため、この対応では変更しない

### 外した場所

- `templates/portfolio/post_detail.html`
  - `AI 支援` セクション全体を削除
  - `紹介文を生成` ボタンを削除
  - `説明文を添削` ボタンを削除
  - `data-ai-form`、`data-ai-result`、`ai_generate_url`、`ai_review_url` 参照を削除
  - 詳細画面は、作品種別、画像プレビュー、アプリ作品確認、作品説明、編集 / 削除導線に集中させる
- `templates/portfolio/post_form.html`
  - `AI 支援` セクション全体を削除
  - 読み手、文体、添削観点の AI 用入力欄を削除
  - `説明文を生成`、`説明文を添削` ボタンを削除
  - `data-ai-post-generate`、`data-ai-post-review`、`data-ai-result`、`ai_generate_url`、`ai_review_url` 参照を削除
  - 投稿フォームは、作品種別、共通情報、画像作品、アプリ作品、公開設定、保存 / キャンセル導線に集中させる
- `static/js/main.js`
  - AI JSON 送信処理を削除
  - AI 結果表示処理を削除
  - AI 結果を説明文へ反映する処理を削除
  - 残す処理は、作品種別に応じた入力エリアの表示補助と削除確認のみ
- `static/css/style.css`
  - `.ai-assist-panel`
  - `.ai-action-grid`
  - `.ai-tool`
  - `.ai-result-text`
  - 上記の AI UI 専用スタイルを削除

### 導線整理

- 投稿フォーム
  - AI 支援を外しても、上から順に `作品種別`、`共通情報`、`画像作品 / アプリ作品`、`公開設定`、`保存 / キャンセル` で自然に完結する
  - 作品説明欄の補助文は AI 前提ではなく、企業閲覧者が制作意図、使い方、工夫した点を把握するための手書き説明として残す
- 投稿詳細
  - AI 支援欄を外した後も、画像作品は画像プレビュー、アプリ作品はデモ / ファイル導線と確認ポイント、共通で作品説明を表示する
  - 編集可能ユーザーには従来通り編集 / 削除導線を表示する
- 公開画面全体
  - 企業閲覧者はログインなしで一覧と詳細を閲覧する
  - ログイン済みユーザーは投稿作成と自分の投稿編集へ進む
  - staff は管理画面入口へ進む

### 残る確認点

- backend 側で `ai_generate_url` / `ai_review_url` を context に渡し続けるかは builder-backend 側の整理対象
- `apps.ai_assist` を設定や URL から外すかは rules / builder-backend の判断対象
