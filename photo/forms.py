from django.forms import ModelForm
from .models import PhotoPost

# Djangoのフォーム機能を使って、PhotoPostモデルに基づいたフォームを作成
# ModelForm は Djangoのフォームクラスの一種で、
# モデル(データベースのテーブル)と連携してフォームを自動作成
class PhotoPostForm(ModelForm):
    class Meta:
        model = PhotoPost
        fields = ['category','title','comment','image1','image2']