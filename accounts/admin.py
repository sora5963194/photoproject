from django.contrib import admin

# Register your models here.
# CustomUserをインポート
from .models import CustomUser

class CustomUserAdmin(admin.ModelAdmin):

    # レコード一覧にidとusernameを表示
    # 管理画面の一覧ページで表示するカラム（列）を指定します
    list_display = ('id', 'username')

    # 表示するカラムにリンクを設定
    # 一覧ページで、どの項目をクリックすると
    # 詳細ページに移動できるかを指定します
    list_display_links = ('id', 'username')

# Django管理サイトに CustomUser,CustomUserAdminを登録する
# 第二引数に CustomUserAdmin を指定することで、
# 表示方法をカスタマイズした設定が反映されます
admin.site.register(CustomUser,CustomUserAdmin)