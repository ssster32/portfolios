from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.portfolio.models import Post


class DashboardAccessTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.staff_user = User.objects.create_user(
            username="staff",
            password="pass",
            is_staff=True,
        )
        self.regular_user = User.objects.create_user(
            username="student",
            password="pass",
        )
        self.public_post = Post.objects.create(
            author=self.regular_user,
            title="公開投稿",
            description="公開されている投稿です。",
            is_public=True,
        )
        self.private_post = Post.objects.create(
            author=self.regular_user,
            title="非公開投稿",
            description="管理者だけが一覧確認できます。",
            is_public=False,
        )
        self.app_post = Post.objects.create(
            author=self.regular_user,
            work_type=Post.WorkType.APP,
            title="アプリ作品投稿",
            description="デモURLを確認する投稿です。",
            external_url="https://example.com/app",
            is_public=True,
        )

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("dashboard:index"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("accounts:login"), response["Location"])

    def test_regular_user_is_forbidden(self):
        self.client.force_login(self.regular_user)

        response = self.client.get(reverse("dashboard:index"))

        self.assertEqual(response.status_code, 403)

    def test_staff_user_can_view_dashboard_lists(self):
        self.client.force_login(self.staff_user)

        for route in ("dashboard:index", "dashboard:user_list", "dashboard:post_list"):
            with self.subTest(route=route):
                response = self.client.get(reverse(route))
                self.assertEqual(response.status_code, 200)

    def test_staff_post_list_includes_private_posts(self):
        self.client.force_login(self.staff_user)

        response = self.client.get(reverse("dashboard:post_list"))

        self.assertContains(response, self.public_post.title)
        self.assertContains(response, self.private_post.title)
        self.assertContains(response, "画像作品")
        self.assertContains(response, "アプリ作品")

    def test_staff_can_filter_post_list_by_work_type(self):
        self.client.force_login(self.staff_user)

        response = self.client.get(
            reverse("dashboard:post_list"),
            {"work_type": Post.WorkType.APP},
        )

        self.assertContains(response, self.app_post.title)
        self.assertNotContains(response, self.public_post.title)

    def test_staff_post_detail_shows_work_type_sections(self):
        self.client.force_login(self.staff_user)

        response = self.client.get(reverse("dashboard:post_detail", args=[self.app_post.pk]))

        self.assertContains(response, "アプリ作品")
        self.assertContains(response, "ユーザー投稿の確認")
        self.assertContains(response, "企業閲覧公開の確認")
        self.assertContains(response, "デモ / 公開 URL")

    def test_staff_post_delete_confirmation_shows_admin_review_fields(self):
        self.client.force_login(self.staff_user)

        response = self.client.get(reverse("dashboard:post_delete", args=[self.app_post.pk]))

        self.assertContains(response, "アプリ作品")
        self.assertContains(response, "公開中")
        self.assertContains(response, "URL")
        self.assertContains(response, "企業閲覧側")

    def test_staff_can_delete_post_from_dashboard(self):
        self.client.force_login(self.staff_user)

        response = self.client.post(reverse("dashboard:post_delete", args=[self.private_post.pk]))

        self.assertRedirects(response, reverse("dashboard:post_list"))
        self.assertFalse(Post.objects.filter(pk=self.private_post.pk).exists())
