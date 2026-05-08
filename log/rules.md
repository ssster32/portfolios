# rules log

## 2026-05-01

- `basis/03_RULES_BRANCH.md` に従い rules 作業を開始
- 基準文書として `basis/01_README.md` `basis/02_FLOW.md` `basis/04_AI_MIN_BASE.md` `basis/05_ROOT_MIN_TEMPLATE.md` を確認
- ルート文書として `docs/project/ROOT.md` を新規作成
- 現状は `basis/` 文書群のみ存在し、プロジェクト概要は未共有
- 実装は行わず、`builder` 単一前提の仮置きで骨格のみ整備
- ユーザー共有の企画内容を反映し、ユーザー向けポートフォリオ投稿サイトとして具体化
- 投稿、AI、管理導線の分離を見込み、`builder-frontend` `builder-backend` `builder-admin` へ分割方針を更新
- ユーザー指示に合わせ、構成設計とアプリ分割も `rules` が先に決める方針へ変更
- Django 構成は `config/` と `apps/` 分離、アプリは `accounts` `portfolio` `ai_assist` `dashboard` の4分割で仮決定
- 各ブランチの初動を揃えるため `docs/project/BRANCH_START.md` を追加
- 共有ファイルの主担当を仮固定
  - `templates/base.html`: builder-frontend
  - `config/settings/base.py`: builder-backend
  - `config/urls.py`: builder-backend
- 企画の利用者像を「ユーザーが投稿、会社が閲覧、管理が運営」に更新
- 成果物イメージを「画像作品」と「アプリ作品」の 2 系統として再定義
- 次に必要なこと:
  - AI 接続方式と管理画面方式を決める
  - 公開範囲とアップロード方針を決める
