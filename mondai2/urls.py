from django.urls import path
from . import views

app_name='mondai2'
urlpatterns=[
    path('', views.StartView.as_view(), name='start'),

    path(
        # 問い合わせページのURLは「contact/」
        'contact/',
        # viewsモジュールのContactViewを実行
        views.Contact2View.as_view(),
        # URLパターンの名前を'contact'にする
        name='contact'
    )
]
