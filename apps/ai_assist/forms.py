from django import forms

from apps.portfolio.models import Post


class GeneratePostTextForm(forms.Form):
    work_type = forms.ChoiceField(choices=Post.WorkType.choices, required=False)
    title = forms.CharField(max_length=120, required=True)
    description_seed = forms.CharField(required=False)
    target_reader = forms.CharField(max_length=120, required=False)
    tone = forms.CharField(max_length=80, required=False)
    post_id = forms.IntegerField(required=False, min_value=1)


class ReviewPostTextForm(forms.Form):
    text = forms.CharField(required=True)
    goal = forms.CharField(max_length=200, required=False)
    post_id = forms.IntegerField(required=False, min_value=1)
