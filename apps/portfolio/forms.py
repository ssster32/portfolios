import base64

from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = (
            "work_type",
            "title",
            "description",
            "image",
            "file",
            "external_url",
            "is_public",
        )
        labels = {
            "work_type": "作品種別",
            "title": "作品タイトル",
            "description": "作品説明",
            "image": "代表画像",
            "file": "補助ファイル",
            "external_url": "公開URL・デモURL",
            "is_public": "企業閲覧者へ公開する",
        }
        help_texts = {
            "work_type": "画像作品かアプリ作品を選んでください。画面表示と必須項目はこの種別を基準にします。",
            "title": "一覧と詳細で表示される作品名です。",
            "description": "企業閲覧者に伝えたい制作意図、工夫点、使用技術などを書いてください。",
            "image": "画像作品では必須です。アプリ作品では任意のサムネイルとして使えます。",
            "file": "アプリ作品では公開URLがない場合に提出ファイルとして使えます。画像作品では任意の補足資料です。",
            "external_url": "アプリ作品では提出ファイルがない場合に必須です。公開中のアプリ、デモ、リポジトリなどのURLを入力してください。",
            "is_public": "オンにすると未ログインの企業閲覧者にも表示されます。",
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        image = self.cleaned_data.get("image")

        if image and hasattr(image, "read"):
            instance.image_content_type = getattr(image, "content_type", "") or "application/octet-stream"
            instance.image_data = base64.b64encode(image.read()).decode("ascii")
            image.seek(0)

        if commit:
            instance.save()
            self.save_m2m()
        return instance
