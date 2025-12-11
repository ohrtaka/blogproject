from django.contrib import admin

# Register your models here.
# modelsからMondai2Postクラスをインポート
from .models import Mondai2Post

# Django管理サイトにMondai2Postを登録
admin.site.register(Mondai2Post)
