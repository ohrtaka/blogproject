from django.shortcuts import render

# django.views.genericからListViewをインポート
from django.views.generic import ListView

# モデルMondai2Postをインポート
from .models import Mondai2Post

# django.views.genericからFormViewをインポート
from django.views.generic import FormView
# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
# formsモジュールからContactFormをインポート
from .forms import Contact2Form
# django.contribからmessagesをインポート
from django.contrib import messages
# django.core.mailモジュールからEmailMessageをインポート
from django.core.mail import EmailMessage



class StartView(ListView):
    '''トップページのビュー
    
    投稿記事を一覧表示するのでListViewを継承する
    
    Attributes:
      template_name: レンダリングするテンプレート
      context_object_name: object_listキーの別名を設定
      queryset: データベースのクエリ
    '''

    # index.htmlをレンダリングする
    template_name ='start.html'

    # object_listキーの別名を設定
    context_object_name = 'orderby_records'

    # モデルMondai2Postのオブジェクトにorder_by()を適用して
    # Mondai2Postのレコードを投稿日時の降順で並べ替える
    queryset = Mondai2Post.objects.order_by('-posted_at')


    # ここを追記（投稿一覧＋問い合わせフォーム」を1ページに統合）
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)    #{'orderby_records}を取得
        ctx['form'] = Contact2Form()                #フォームのインスタンスを作って、テンプレートに渡すformとして追加
        return ctx                                  #ctxは「orderby_records」と「form」を含んだ辞書を返す



class Contact2View(FormView):
    '''問い合わせページを表示するビュー
    フォームで入力されたデータを取得し、メールの作成と送信を行う
    '''
    # contact.htmlをレンダリングする
    template_name='start.html'
    # クラス変数form_classにforms.pyで定義したContactFormを設定
    form_class = Contact2Form
    # 送信完了後にリダイレクトするページ
    success_url=reverse_lazy('mondai2:start')

    def form_valid(self, form):
        '''
        FormViewクラスのform_valid()をオーバライド
        フォームのバリデーションを通過したデータがpostされたときに呼ばれる
        メール送信を行う
        parameters:
          form(object): ContactFormのオブジェクト
        Return:
          HttpResponseRedirectのオブジェクト
          オブジェクトをインスタンス化するとsuccess_urlで
          設定されているURLにリダイレクトされる
        '''
        # フォームに入力されたデータをフィールド名を指定して取得
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']
        # メールのタイトルの書式を設定
        subject ='お問い合わせ:{}'.format(title)
        # フォームの入力データの書式を設定
        message = \
          '送信者名:{0}\n メールアドレス:{1}\n タイトル:{2}\n メッセージ:{3}' \
          .format(name, email, title, message)
        # メールの送信元のアドレス
        from_email = 'admin@example.com'
        # 送信先のメールアドレス
        to_list = ['admin@example.com']
        # EmailMessageオブジェクトを生成
        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,
                               )
        # EmailMessageクラスのsend()でメールサーバからメールを送信
        message.send()
        # 送信完了後に表示するメッセージ
        messages.success(
            self.request, 'お問い合わせは正常に送信されました。'
        )
        return super().form_valid(form)
