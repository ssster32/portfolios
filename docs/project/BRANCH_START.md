# BRANCH START

この文書は、各ブランチが最初に受け取る着手指示です。
全ブランチは、作業前に `docs/project/ROOT.md` を確認します。

## 共通前提

- `ROOT.md` を基準文書として扱う
- 自分の `FILE BOUNDARY` 外は編集しない
- 接点ファイルは独断で構造変更しない
- 迷った点、越境が必要な点、未確定事項は `log/<branch-name>.md` に残す
- 今回のプロジェクトは Django + SQLite 前提で進める
- 現在の実装は Django 構成で進んでいるため、builder 作業はその成果物を前提に継続する
- アプリ分割は `accounts` `portfolio` `ai_assist` `dashboard` を前提にする
- 管理画面は初期方針として独自画面前提で進める
- エンドユーザー像は次の 3 者を基準にする
  - ユーザー: ポートフォリオを投稿する
  - 会社: ポートフォリオを閲覧する
  - 管理: 投稿とユーザーを管理する
- ポートフォリオ成果物は「画像作品」と「アプリ作品」の 2 系統を想定する

## ブランチ一覧

- `rules`
- `builder-frontend`
- `builder-backend`
- `builder-admin`
- `tester`

## `rules` の最初の指示

- `ROOT.md` とこの文書を維持する
- 共有ファイルの主担当を先に定義する
- 次の接点ファイルを先に管理対象として明記する
  - `config/settings/base.py`
  - `config/urls.py`
  - `templates/base.html`
- AI 接続方式、アップロード保存方式、公開範囲を `OPEN POINTS` で管理する
- 他ブランチの相談先として、境界と変更可否を先に返す

最初にやること:

1. 共有ファイルの主担当を決める
2. ブランチごとの接点を `ROOT.md` に反映する
3. 未確定事項を `OPEN POINTS` に整理する

## `builder-frontend` の最初の指示

- 担当範囲:
  - `templates/accounts/`
  - `templates/portfolio/`
  - `static/css/`
  - `static/js/`
- 触ってよいもの:
  - 利用者向け画面
  - 投稿一覧、投稿詳細、投稿作成、投稿編集の UI
  - ログイン、登録画面の UI
- 触ってはいけないもの:
  - 認証ロジック
  - DB モデル
  - AI 接続処理

最初にやること:

1. 画面一覧を洗い出す
2. `base.html` に依存する共通レイアウト要素を整理する
3. 必要なテンプレート一覧を `log/builder-frontend.md` に書く
4. フロント側で backend に必要なデータ項目を列挙する

着手メモ:

- Bootstrap を使ってシンプルで見やすい UI を前提にする
- 投稿詳細画面には AI 支援 UI の差し込み余地を残す
- 共通レイアウト変更は独断で行わず rules に確認する

## `builder-backend` の最初の指示

- 担当範囲:
  - `apps/accounts/`
  - `apps/portfolio/`
  - `apps/ai_assist/`
- 触ってよいもの:
  - Django モデル
  - ビュー
  - フォーム
  - 認証処理
  - AI 接続層
- 触ってはいけないもの:
  - 管理画面専用 UI
  - 公開画面のデザイン判断

最初にやること:

1. 各アプリの責務を分ける
2. モデル案を洗い出す
3. URL とビューの責務分担を整理する
4. AI 機能の入出力を仮定義する
5. `config/settings/base.py` と `config/urls.py` の変更候補を `log/builder-backend.md` に書く

着手メモ:

- `accounts` は登録、ログイン、ログアウトだけに寄せる
- `portfolio` は投稿 CRUD と一覧表示の中心にする
- `ai_assist` は投稿本文支援に責務を限定する
- 接点ファイルは変更前に rules 判断を待つ

## `builder-admin` の最初の指示

- 担当範囲:
  - `apps/dashboard/`
  - `templates/dashboard/`
- 触ってよいもの:
  - 管理者向け一覧、詳細、削除導線
  - 管理画面の UI
  - 管理操作の画面フロー
- 触ってはいけないもの:
  - 一般公開画面
  - 認証の中核ロジック
  - AI 接続の中核ロジック

最初にやること:

1. 管理者が見る画面一覧を出す
2. ユーザー確認、投稿確認、投稿削除の導線を分ける
3. backend に必要な権限情報を列挙する
4. `templates/base.html` との接点を `log/builder-admin.md` に書く

着手メモ:

- Django admin を使わず独自画面前提で考える
- 管理側の削除操作は確認導線を前提にする
- 権限制御は backend と接点になるため独断で固定しない

## `tester` の最初の指示

- 実装完了前は仕様確認と確認観点整理を行う
- 実装完了後は再現手順つきで不具合を返す

最初にやること:

1. テスト観点を先に列挙する
2. 登録、ログイン、投稿、AI、管理導線の確認順を決める
3. 失敗時の確認観点を `log/tester.md` に書く

着手メモ:

- 今は実装前なので、動作確認ではなく確認観点の準備が中心
- 問題報告は「手順」「期待結果」「実際結果」で残す

## 2026-05-07 時点の進捗反映

- `builder-backend`
  - Django プロジェクト構成、`accounts`、`portfolio`、`ai_assist` の最小骨組みは実装済み
  - `check` と `migrate` は通過済み
- `builder-frontend`
  - 公開向けテンプレート群と共通 `base.html`、共通 CSS / JS は追加済み
- `builder-admin`
  - `apps/dashboard/` と `templates/dashboard/` の骨組みは追加済み
- `tester`
  - これから実画面ベースの確認へ入りやすい段階

## 2026-05-07 以降の更新指示

### `builder-frontend`

次にやること:

1. 実装済み URL 名と template 内の参照名を照合する
2. `PostForm` の実フィールドに合わせて公開投稿フォームの表示を確定する
3. AI 支援 UI の入力欄、結果表示欄、エラー表示欄を投稿フォームまたは詳細画面へ実装する
4. 管理画面リンクの差し込み条件を backend の `is_staff` 前提に合わせて整理する
5. 画像作品とアプリ作品で、一覧カードと詳細表示をどう見せ分けるかを整理する

注意:

- `portfolio:post_update` ではなく `portfolio:post_edit` が実装済み名
- backend の context とずれがあれば log に残してから調整依頼する

### `builder-backend`

次にやること:

1. frontend が使う context 名と URL 名を固定する
2. `dashboard` 接続後の `config/settings/base.py` `config/urls.py` を整える
3. AI エンドポイントの request / response 形式を固定する
4. 管理画面が使う一覧、詳細、削除のデータ取得条件を固める
5. 画像作品とアプリ作品をどう受けるかの仮ルールを log に明記する

注意:

- `MEDIA_ROOT` は `static/uploads/` 仮置きなので後で見直す前提を残す
- AI は現在スタブ実装なので、UI 側へ返すキー名を変えすぎない

### `builder-admin`

次にやること:

1. `apps/dashboard/` の実装内容を backend の権限制御と照合する
2. ユーザー一覧、投稿一覧、削除確認の画面遷移を実データ前提で詰める
3. `config/urls.py` の接続状況と URL 名を backend と合わせる
4. 管理画面から見える投稿範囲と削除後遷移を固定する
5. 管理者に必要な確認項目を、ユーザー投稿と企業閲覧の観点で整理する

注意:

- `config/urls.py` と権限制御は builder-backend 主担当
- 共通ナビへの管理画面入口追加は builder-frontend 主担当

### `tester`

次にやること:

1. 認証画面が表示できるか確認する
2. 投稿一覧、詳細、作成、編集、削除の基本導線を確認する
3. AI エンドポイントが最低限応答するか確認する
4. 管理者アカウントで dashboard 導線に入れるか確認する
5. 画像作品とアプリ作品の見え方が企画意図に合うか確認する

注意:

- 画面崩れと 500 エラーの切り分けを分けて記録する
- AI は現時点では本接続でなくスタブ応答前提で確認する
