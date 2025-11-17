from django.urls import path
from . import views
 
app_name = 'photo'
 
urlpatterns = [
    # photoアプリへのアクセスはviewsモジュールのIndexViewを実行
    path('', views.IndexView.as_view(), name='index'),

    path('post/',views.CreatePhotoView.as_view(),name='post'),

    path('post_done/',views.PostSuccessView.as_view(),name='post_done'),

    path('photos/<int:category>',views.CategoryView.as_view(),name='photos_cat'),

    path('user-list/<int:user>',views.UserView.as_view(),name='user_list'),

    # 詳細ページ
    path('photo_detail/<int:pk>',views.DetailView.as_view(),name='photo_detail'),

    # マイページ
    path('mypage/',views.MypageView.as_view(),name='mypage'),

    # 削除ページ
    path('photo/<int:pk>/delete/',views.PhotoDeleteView.as_view(),name='photo_delete'),
]

# html → urls  → views