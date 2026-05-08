# ROOT

## SOURCE OF TRUTH

- 基準:
  - `/Users/3d08/Downloads/Portfo/basis/01_README.md`
  - `/Users/3d08/Downloads/Portfo/basis/02_FLOW.md`
  - `/Users/3d08/Downloads/Portfo/basis/03_RULES_BRANCH.md`
  - `/Users/3d08/Downloads/Portfo/basis/04_AI_MIN_BASE.md`
  - `/Users/3d08/Downloads/Portfo/basis/05_ROOT_MIN_TEMPLATE.md`
- このルート文書を、このワークスペースの作業基準として扱う
- `rules` が先に構成、アプリ分割、接点、共有ファイル方針を決める
- 曖昧な点、境界変更、担当変更は会話だけで閉じず、まずこの文書へ戻す

## PROJECT SNAPSHOT

- 何を作るか: ポートフォリオショーケースプロジェクト
- 企画名: ポートフォリオショーケースプロジェクト
- 作成日: 2026-05-01
- 作成者: PythonAI実践科
- 誰が使うか:
  - ユーザー: ポートフォリオをアップロードする
  - 会社: ポートフォリオを閲覧する
  - 管理: 全体を管理する
- 今回まず作る範囲:
  - ユーザー登録、ログイン、ログアウト
  - 投稿一覧、投稿詳細、投稿作成、投稿編集、投稿削除
  - AI による投稿文生成、添削、作品評価の最小骨組み
  - 管理者によるユーザー確認、投稿確認、投稿削除
- 今回はやらない範囲:
  - 本番公開対応
  - 大規模運用向け DB 変更
  - 高度な推薦、分析、通知機能
  - 技術候補の最終確定
- 技術や土台の前提:
  - フロントエンドは `WordPress` または `HTML/CSS/JavaScript/Bootstrap` の候補段階
  - バックエンドは Django を主候補とする
  - DB は `SQLite` または `MySQL` の候補段階
  - ホスティングは `ローカル環境` `Render` `PythonAnywhere` の候補段階
  - ソース管理は GitHub 前提
  - 現在のワークスペースには `basis/` 文書群のみがある
- 既にあるファイルや資産:
  - `basis/*.md`
  - 企画概要テキスト
- 不明点:
  - AI 機能で使用するモデルと接続方法
  - 企業閲覧者の公開範囲と認証要否
  - 画像作品とアプリ作品の保存方法と容量制約
  - 案内用サイトや導線との連携方法
  - Git 管理の開始タイミング
  - WordPress を完全に外すかどうか

## BASE FILE STRUCTURE

```text
Portfo
├─ basis/
│  ├─ 01_README.md
│  ├─ 02_FLOW.md
│  ├─ 03_RULES_BRANCH.md
│  ├─ 04_AI_MIN_BASE.md
│  ├─ 05_ROOT_MIN_TEMPLATE.md
│  └─ 99_HANDOFF_INSTRUCTION.md
├─ docs/
│  └─ project/
│     └─ ROOT.md
├─ config/
│  ├─ settings/
│  │  ├─ base.py
│  │  ├─ local.py
│  │  └─ __init__.py
│  ├─ urls.py
│  ├─ asgi.py
│  └─ wsgi.py
├─ apps/
│  ├─ accounts/
│  ├─ portfolio/
│  ├─ ai_assist/
│  └─ dashboard/
├─ templates/
│  ├─ base.html
│  ├─ accounts/
│  ├─ portfolio/
│  ├─ ai_assist/
│  └─ dashboard/
├─ static/
│  ├─ css/
│  ├─ js/
│  └─ uploads/
└─ log/
   ├─ architect.md
   ├─ builder-admin.md
   ├─ builder-backend.md
   ├─ builder-frontend.md
   ├─ rules.md
   └─ tester.md
```

- 現在の実装は Django 構成で進んでいるため、以後の builder 作業はこの構成を基準にする
- 共有テンプレートは `templates/base.html` を入口にする
- 作品アップロードは開発初期はローカル保存前提で進んでいる
- ただし保存先は `static/uploads/` 仮置きのまま固定せず、画像作品とアプリ作品に分けて見直す

## LOG FILES

```text
log/
├─ rules.md
├─ architect.md
├─ builder-frontend.md
├─ builder-backend.md
├─ builder-admin.md
└─ tester.md
```

- 各ロールは自分の log を使う
- 判断、仮置き、戻し先、境界相談を残す

## ROOT VIEW

```text
Portfo
├─ docs / project / rules
│  └─ ルート文書、構成、アプリ分割、境界、接点、未確定事項を管理する
├─ branch / builder-frontend
│  └─ 公開画面、フォーム、レイアウト、操作導線を実装する
├─ branch / builder-backend
│  └─ 認証、投稿、AI 連携、DB を実装する
├─ branch / builder-admin
│  └─ 管理者向け確認画面と管理操作を実装する
└─ branch / tester
   └─ 実装後に主要導線と違和感を確認する
```

- 投稿、AI、管理画面で接点が増えるため `builder-*` 分割前提に更新する
- 接点ファイルと共有構成は `rules` が先に確定する

## ROLE SET

- rules: 文書、境界、接点、進行判断を管理する
- builder-frontend: 利用者向け画面と操作導線を担当する
- builder-backend: Django のモデル、ビュー、認証、AI 接続を担当する
- builder-admin: 管理画面と管理操作を担当する
- tester: 完成度確認と再現可能な不具合報告を担当する

## ROLE ABILITY

### rules

- 要件整理: ユーザー共有の概要から最低限の作業基準を作る
- 優先順位: 実装より先に境界、接点、戻り先を整える
- 担当分割: builder 分割と担当範囲を先に決める
- 境界管理: FILE BOUNDARY を文書化し、越境変更を止める
- 構成設計: Django 構成、アプリ分割、共有ファイル方針を決める
- 文書更新: 仮置き、保留、変更理由を ROOT と log に残す
- 進行判断: 未確定事項を OPEN POINTS へ戻しながら前進させる

### builder / builder-*

- 実装範囲: rules が確定した範囲だけを実装する
- 既存パターン: Django と画面側の共通方針に合わせる
- エラー修正: 自分の変更で発生した明確なエラーを一次対応する
- 境界外の相談先: rules
- 報告する問題: 越境が必要な修正、接点変更、仕様不明点

### tester

- 確認範囲: 実装済み導線、主要操作、エラー表示、体験上の違和感
- 主要な操作: 実装後にルート導線を通して確認する
- 問題の報告方法: 再現手順、期待結果、実際結果を残す
- 再確認する条件: builder 修正後、または仕様変更後
- 完成判断: 危険な未解決が残るかどうかを切り分ける

## BRANCH ROLE

### `docs / project / rules`

- やること:
  - ルート文書の維持
  - 担当境界の定義
  - 接点の先出し
  - 保留事項の明文化
- やらないこと:
  - アプリ実装
  - 技術選定の独断確定
  - 接点未定義のままの広範囲変更
- FILE BOUNDARY
  - 主担当:
    - `docs/project/ROOT.md`
    - `log/rules.md`
  - 接点:
    - `basis/*.md`
    - 今後作る共有仕様書、構成図、担当分割図
  - 持ち分:
    - ルール、境界、接点、保留事項、担当定義
  - 編集権限:
    - 単独編集可能:
      - `docs/project/ROOT.md`
      - `log/rules.md`
    - 条件付き編集:
      - 共有仕様書や接点文書は変更理由を残したうえで更新
    - 編集禁止:
      - builder 実装ファイル

### `branch / builder-frontend`

- やること:
  - 公開向け画面の UI 実装
  - 投稿一覧、詳細、作成、編集フォームの見た目と導線整備
  - 認証画面の表示実装
  - 画像作品とアプリ作品の見せ方を UI 上で切り分ける
- やらないこと:
  - Django モデルや認証ロジックの独断変更
  - AI 接続処理の実装
  - 管理者権限ロジックの実装
- FILE BOUNDARY
  - 主担当:
    - `log/builder-frontend.md`
    - `templates/portfolio/`
    - `templates/accounts/`
    - `static/css/`
    - `static/js/`
    - 公開 UI コンポーネント
  - 接点:
    - `templates/base.html`
    - Django フォーム定義
    - 投稿詳細画面で使う AI 操作 UI
  - 持ち分:
    - HTML、CSS、JavaScript、Bootstrap による利用者向け UI
    - 会社閲覧者が見やすい一覧、詳細レイアウト
  - 編集権限:
    - 単独編集可能:
      - `log/builder-frontend.md`
      - 割り当て済みテンプレート、静的ファイル
    - 条件付き編集:
      - `templates/base.html` の変更は主担当として実施し、管理画面入口追加は rules 判断を通す
    - 編集禁止:
      - `docs/project/ROOT.md`
      - backend、admin の専用 log と主担当実装

### `branch / builder-backend`

- やること:
  - Django 認証、投稿、DB モデル実装
  - AI 投稿文生成、添削の接続実装
  - 投稿 CRUD のサーバー側処理
  - 画像作品とアプリ作品を扱う投稿データ構造の整理
- やらないこと:
  - UI デザインの独断変更
  - 管理画面専用の体験設計
  - 接点未確定状態での広範囲設定変更
- FILE BOUNDARY
  - 主担当:
    - `log/builder-backend.md`
    - `apps/accounts/`
    - `apps/portfolio/`
    - `apps/ai_assist/`
  - 接点:
    - `config/settings/base.py`
    - `config/urls.py`
    - 共通フォーム
    - 保存先設定
  - 持ち分:
    - サーバー側ロジック、DB、認証、AI 連携
    - 投稿種別ごとの入力項目整理
  - 編集権限:
    - 単独編集可能:
      - `log/builder-backend.md`
      - 割り当て済みサーバー側実装
    - 条件付き編集:
      - `config/settings/base.py` と `config/urls.py` は主担当として実施する
      - `dashboard/` ルート追加は builder-admin の要求を受けて反映する
    - 編集禁止:
      - `docs/project/ROOT.md`
      - frontend、admin の専用 log と主担当実装

### `branch / builder-admin`

- やること:
  - 管理者向けユーザー確認画面の実装
  - 管理者向け投稿確認、削除導線の実装
  - 管理操作の権限制御確認
  - 管理者がユーザー投稿を確認しやすい導線整理
- やらないこと:
  - 一般公開画面の独断変更
  - AI 接続処理の独断変更
  - 権限モデル未確定での越境実装
- FILE BOUNDARY
  - 主担当:
    - `log/builder-admin.md`
    - `apps/dashboard/`
    - `templates/dashboard/`
  - 接点:
    - 認証と権限制御
    - 投稿モデル
    - `templates/base.html`
  - 持ち分:
    - 管理導線と管理操作 UI
  - 編集権限:
    - 単独編集可能:
      - `log/builder-admin.md`
      - 割り当て済み管理画面実装
    - 条件付き編集:
      - `config/urls.py` の変更は builder-backend に依頼する
      - `templates/base.html` の変更は builder-frontend に依頼する
      - 権限設定は builder-backend と整合を取る
    - 編集禁止:
      - `docs/project/ROOT.md`
      - frontend、backend の専用 log と主担当実装

### `branch / tester`

- やること:
  - 動作確認
  - 違和感の洗い出し
  - 再現手順付きの報告
- やらないこと:
  - 実装方針の独断変更
  - 基準文書の上書き
- FILE BOUNDARY
  - 主担当:
    - `log/tester.md`
    - 今後作る検証メモや確認結果文書
  - 接点:
    - 実装済み全体
    - エラー表示やテスト用設定
  - 持ち分:
    - 確認記録、再現手順、危険度の切り分け
  - 編集権限:
    - 単独編集可能:
      - `log/tester.md`
      - tester 専用の検証記録
    - 条件付き編集:
      - テスト補助用ファイルは rules 判断に従う
    - 編集禁止:
      - 本番実装の独断修正

## OPEN POINTS

- 未確定事項:
  - AI 機能で使用する API、モデル、認証方法
  - 画像作品とアプリ作品の最終入力方式
  - アプリ作品をファイルで受けるか URL で受けるか
  - 作品閲覧の公開範囲
  - 企業向け公開方法
  - DB を SQLite のまま進めるか MySQL を視野に入れるか
  - ホスティング先をどこで想定するか
- 曖昧な境界:
  - AI 操作 UI と AI サーバー処理の接点
  - 画像投稿とアプリ投稿でフォームを分けるか共通化するか
- 今はこう仮置きする:
  - builder は `builder-frontend` `builder-backend` `builder-admin` に分ける
  - 現在の実装が Django で進んでいるため、当面は Django + Bootstrap 系で前進する
  - DB は開発初期のみ SQLite 前提で進める
  - アプリ分割は `accounts` `portfolio` `ai_assist` `dashboard` とする
  - 管理画面は初期方針として独自画面を前提にする
  - `templates/base.html` の主担当は builder-frontend とする
  - `config/settings/base.py` と `config/urls.py` の主担当は builder-backend とする
  - ポートフォリオ投稿は「画像作品」と「アプリ作品」の 2 系統を想定する
  - アプリ作品は初期仮置きとして `file` または `external_url` のいずれかで受ける
- 仮置きの履歴:
  - 2026-05-01: `basis/` 文書群のみ存在する初期状態として本書を作成
  - 2026-05-01: 企画概要共有を受け、ポートフォリオ投稿サイト案として更新
  - 2026-05-07: 利用者像と成果物イメージを「ユーザーが投稿、会社が閲覧、管理が運営」「画像作品とアプリ作品」に更新
- 後でルール化すること:
  - 命名規則
  - AI 接続層の責務分離
  - 共有設定ファイルの変更フロー
  - 投稿種別ごとの必須入力ルール

## RULE

- ルート文書を基準として扱う
- UI 候補や実装案よりこの文書を優先する
- 曖昧さが出たらここに戻す
- 範囲がぶつかったら先にここを更新する
- 越境が必要なら、編集せず `OPEN POINTS` または rules log に戻す

## SHARED FILE RULE

- 接点ファイルの構造変更は次に限定する
  - rules
  - その接点の主担当
- 他の担当は、利用を優先し、破壊的変更を行わない
