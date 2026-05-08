# Render Free Deploy Guide

このプロジェクトは Django アプリなので、Render では Static Site ではなく Free の Web Service と Free Postgres で公開します。

## 無料枠での注意

- Web Service は 15 分ほどアクセスがないとスリープし、次のアクセス時に起動まで約 1 分かかります。
- Free Postgres は作成から 30 日で期限切れになります。チーム確認用の一時公開として使ってください。
- Free Web Service のファイルシステムは永続化されません。投稿の画像/ファイルアップロードは再デプロイ、再起動、スリープ復帰などで消える可能性があります。

## 事前準備

1. このフォルダを GitHub リポジトリに push します。
2. `render.yaml`、`requirements.txt`、`build.sh`、`config/settings/production.py` が含まれていることを確認します。

## Render 側の手順

1. [Render Dashboard](https://dashboard.render.com/) にログインします。
2. `New` から `Blueprint` を選びます。
3. GitHub 連携を求められたら、このリポジトリを選んで Connect します。
4. Blueprint 名は `portfo` などで OK です。
5. 内容確認画面で以下になっていることを確認します。
   - Web Service: `portfo`
   - Plan: `Free`
   - Database: `portfo-db`
   - Database Plan: `Free`
6. `Apply` を押します。
7. Build と Deploy が完了したら、表示される `https://...onrender.com` の URL をチームに共有します。

## デプロイ後に管理者ユーザーを作る

Render Dashboard で `portfo` の Web Service を開き、`Shell` から次を実行します。

```bash
python manage.py createsuperuser
```

作成後は `/admin/` からログインできます。

## 手動設定で作る場合

Blueprint を使わない場合は、先に Free Postgres を作成し、Web Service に以下を設定します。

- Runtime: `Python 3`
- Plan: `Free`
- Build Command: `./build.sh`
- Start Command: `python -m gunicorn config.asgi:application -k uvicorn.workers.UvicornWorker`
- Environment Variables:
  - `DATABASE_URL`: Postgres の Internal Database URL
  - `DJANGO_SETTINGS_MODULE`: `config.settings.production`
  - `SECRET_KEY`: Render の Generate で作成
  - `WEB_CONCURRENCY`: `2`
