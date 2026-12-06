"""Japanese website copy. Product examples retain the input and output scripts."""

UI = {
    "skip": "本文へ", "nav": "サイト内ナビゲーション", "langs": "言語", "foot": "関連リンク",
    "home": "ホーム", "guides": "使い方", "changelog": "更新履歴", "support": "サポート",
    "privacy": "プライバシーポリシー", "vertical": "縦書きカード",
    "download": "App Storeでダウンロード", "count": "約{n}文字",
    "imprint": "Appleデバイスで中国語を変換", "note": "補足",
}

SUPPORT = {
    "title": "サポート", "intro": "ご質問や不具合は開発者までお知らせください。2.4の変換結果については、変換元・変換先と地域の用語設定をご記入ください。画像認識の対象は中国語と英語です。認識結果を報告する際は、問題を再現できる公開サンプルがあると確認に役立ちます。",
    "email_label": "メールで問い合わせる", "restore_title": "購入と復元",
    "restore_body": "Proを復元するには、購入時と同じApple Accountでサインインし、アプリ内で購入を復元してください。返金の申請はAppleが受け付けています。",
    "refund_label": "Appleに返金を申請", "details_lead": "お問い合わせの際にお知らせください",
    "details": ["デバイスの機種", "OSのバージョン", "アプリのバージョン", "問題を再現する手順"],
    "warning": "パスワード、確認コード、機密情報を含む原文は送信しないでください。",
    "description": "開発者へのお問い合わせ、Proの購入の復元、返金申請について。",
    "email": "support@gewill.org", "refund_url": "https://reportaproblem.apple.com/",
}

PRIVACY = {
    "title": "プライバシーポリシー",
    "description": "OpenCCmanで変換する文章、購入情報、お問い合わせメールの取り扱いについて。",
    "updated": "更新日：2026年12月5日", "back": "ホームに戻る",
    "sections": [
        ["端末内での処理", "OpenCCmanはOpenCCを使って端末上で文章を変換します。入力・読み込み・変換した本文を変換サーバーに送信することはありません。設定と1日の変換回数は端末内に保存します。ファイルの読み込みと書き出しにはシステムのファイル選択画面と、選択した保存先を使用します。2.4の画像の文字認識も端末上で行います。変換履歴は初期設定でオフです。有効にすると、作業画面で変換に成功した原文、結果、設定を端末内に保存します。個別削除と一括削除が可能です。記録をオフにした後も削除でき、保存期間を過ぎた履歴はアプリの実行時に整理します。"],
        ["購入とRevenueCat", 'アプリ内課金にはAppleの決済システムとRevenueCatを使用し、購入の確認、復元、Proの利用資格の管理を行います。RevenueCatは購入記録とアプリユーザー識別子を処理します。OpenCCmanのアカウントを作成する必要はなく、RevenueCatの匿名識別子を使用します。購入サービスに必要な端末の機種、OSとアプリのバージョン、言語、App Storeの国または地域もRevenueCatに送信します。iPhoneとiPadではベンダー識別子（IDFV）も含まれます。RevenueCatは接続元のIPアドレスから国や地域を推定することがあります。同社によれば推定後にIPアドレスは保存されません。購入情報は販売分析にも使われます。詳しくは<a href="https://www.revenuecat.com/privacy">RevenueCatのプライバシーポリシー</a>をご覧ください。'],
        ["カスタマーセンター", "iPhoneとiPadの設定にあるカスタマーセンターはRevenueCatが提供します。開くたびに、利用状況の集計のため、匿名識別子、時刻、言語、表示設定を含むイベントがRevenueCatに記録されます。"],
        ["販売通知", "販売状況を把握するため、RevenueCatは購入イベントを開発者のSlackワークスペースに通知します。通知には匿名のアプリユーザー識別子、商品、購入金額が含まれることがあります。閲覧するのは開発者のみです。識別子を氏名、メールアドレス、広告データと結び付けることはありません。保存期間はSlackワークスペースのデータ保持設定に従います。"],
        ["アクセス許可とお問い合わせ", "Macのグローバルショートカットは、アクセシビリティの許可とクリップボードを使用して、他のアプリで選択した文字をコピーまたは置換します。許可はシステム設定で管理できます。サポート、プライバシー、紹介アプリのリンクを開くと外部サービスに移動します。メールでお問い合わせの場合、開発者は送信元アドレス、本文（下書きにはアプリ名とバージョンが含まれます）、ご自身が追加した情報を受け取ります。サポートメールは開発者のみが閲覧し、お問い合わせへの回答にのみ使用します。メールは開発者のメールボックスに保存され、削除期限は定めていません。"],
        ["連絡先", "プライバシーに関するお問い合わせは support@gewill.org までお送りください。"],
    ],
}

HOME = {
    "title": "OpenCCman — 中国語の簡体字・繁体字変換", "h1": ["読み手に合わせて、", "中国語を変換。"],
    "description": "中国語の簡体字・繁体字や台湾・香港の用語を端末上で変換。原文と結果を並べて変更箇所を確認できます。",
    "intro": '台湾向けの文書に「<span lang=zh-Hans>鼠标</span>」と書くか、「<span lang=zh-Hant-TW>滑鼠</span>」と書くか。OpenCCmanなら、読み手に合わせて中国語の字体と用語を変換し、変わった箇所を確認できます。<a href="changelog.html#version-24">2.4の漢字変換、設定の比較、画像からの文字認識を見る</a>',
    "platforms": "iPhone・iPad・Mac", "features_title": "原文から仕上げまで",
    "features": [
        ["Macで選択した文章を変換", "ショートカットで編集中の選択範囲を置き換えます。操作にはアクセシビリティの許可と対応アプリが必要です。選択範囲やクリップボードが変わると置き換えを中止します。"],
        ["原文と結果を読み比べる", "変換後に差分表示をオンにすると、変更箇所を順にたどれます。コピーや書き出しはプレーンテキストです。原文や設定を変更した場合はもう一度変換してください。"],
        ["TXTファイルをまとめて扱う", "編集できるUTF-8のTXTは10 MiBまで。Proではそれより大きいファイルもMacで1 GiB、iPhone・iPadで100 MiBまで直接変換できます。MacのProでは一度に最大100ファイルを処理できます。"]],
    "fig": dict(app_line="原文・結果", chips=["1ファイル", "UTF-8", "編集は10 MiBまで"], fig_caption="使用例：台湾正体字と台湾の用語", key="キー", layout_label="配置", local="端末内で変換", open="OpenCCmanで開く", other_app="ほかのアプリ", out="結果", replace="変換して置き換える", side="左右", src="原文", stacked="上下"),
    "film_title": "OpenCCman 2.4 の新機能",
    "film_lead": "OpenCCman 2.4 の5つのアップデート：変換元と変換先を指定、台湾の語彙設定を更新、設定を比較してから変換、画像から文字を取り込む、必要なときだけ履歴を保存。iPhone・iPad・Macに対応。",
    "film_note": "新機能紹介・45秒・音楽あり", "film_load": "再生時に読み込み・約24 MB",
    "film_play": "新機能の動画を再生", "film_download": "動画をダウンロード",
    "film_youtube": ("kOINqO56lLY", "YouTube で 4K 版を見る"),
    "guides_body": "変換先の選び方、TXTの容量制限、Macでの選択範囲の操作を解説します。", "guides_link": "使い方一覧へ", "guides_title": "目的別の使い方", "closing_title": "手元の文章で試す", "closing_break": "", "closing_body": "お使いのデバイスにOpenCCmanをダウンロードしてください。",
}
PROOF = dict(alt="一字ずつ変換した場合：{}", caption="OpenCC 1.4.2の実際の変換例", kinds=dict(char="字体", hkv="香港字形", keep="維持", phrase="熟語", twp="台湾の用語", twv="台湾字形"), legend="変換プリセット", live="{preset}：{out}。変更は{n}箇所です。", next="別の例文", notes="変更の内訳", out="結果", presets=dict(s2hk="香港繁体字", s2t="繁体字（OpenCC）", s2twp="台湾正体字＋台湾の用語", t2s="簡体字"), src="原文", summary="原文：{src}。結果：{out}。", to="から")
LOCALES = dict(breadcrumb="パンくずリスト", back="使い方一覧", changelog="更新履歴", cta_body="iPhone・iPad・Macでお試しください。手順どおりに進めない場合はサポートへご連絡ください。", cta_title="自分の文章で試す", download=UI["download"], home="ホーム", hub_description="中国語の変換、地域ごとのプリセット、TXTの扱い方、Macのショートカットを解説します。", hub_lede="短い文章の変換から始め、必要に応じてファイル操作やショートカットを試してみましょう。", hub_title="OpenCCmanの使い方", label="使い方", language="言語", order=["まず短い文章を変換して原文と比較します。","読み手に合わせて変換先の地域を選びます。","TXTの文字コードと容量を確認します。","Macではほかのアプリの選択範囲を変換できます。","OpenCCの辞書と変換の仕組みを確認します。"], order_title="初めて使う方へ", privacy=UI["privacy"], read="手順を見る →", related="関連する使い方", scope="2.3の英語画面を使う場合、ボタンは英語で表示されます。日本語の画面は2.4で利用できます。2.4では、選択部分を複数の設定でプレビューしてから、文書全体に使う設定を選べます。", skip=UI["skip"], start="はじめに", support="サポート")

def guide(title, card, summary, body):
    return dict(title=title, card=card, summary=summary, lede=summary, description=summary, body=body)

ARTICLES = {
    "convert-chinese": guide("中国語の文章を変換する", "最初の文章を変換", "短い文章を入力して、原文と変換結果を比べてみましょう。", """<section><h2>変換の手順</h2><ol class="guide-steps"><li>原文欄に文章を入力するか、貼り付けます。</li><li>読み手に合わせて<a href="choose-preset.html">プリセット</a>を選び、「Convert」（変換）を押します。</li><li>差分表示をオンにして前後の変更箇所へ移動し、固有名詞や専門用語を確認します。原文や設定を変更したら、再度変換してください。</li><li>結果をコピーするか、テキストとして書き出します。差分の装飾は含まれません。</li></ol></section><section><h2>回数と共有</h2><p>無料のホーム画面での変換は1日12回です。失敗やキャンセルは回数に含まれません。iPhone・iPadの共有シートからも最大10 MiBの選択テキストを変換できます。この操作は無料で、ホーム画面の回数を消費しません。</p></section>"""),
    "choose-preset": guide("読み手に合うプリセットを選ぶ", "字体と地域の用語", "「<span lang=zh-Hans>鼠标</span>」を「<span lang=zh-Hant>鼠標</span>」と書くか「<span lang=zh-Hant-TW>滑鼠</span>」と書くかは、字体と地域の用語の選び方で決まります。", """<section><h2>同じ原文を比較する</h2><dl class="guide-definitions"><dt>香港繁体字</dt><dd>香港で使う繁体字の字形に整えます。</dd><dt>繁体字（OpenCC）</dt><dd>OpenCC標準の繁体字に変換します。</dd><dt>台湾正体字＋台湾の用語</dt><dd>台湾の字形と辞書にある地域の用語を使います。</dd><dt>簡体字</dt><dd>標準の簡体字に変換します。地域の用語も戻したい場合は変換元を設定します。</dd></dl></section><section><h2>変換元も確認する</h2><p>台湾・香港の文章を簡体字に戻す場合は変換元の地域を選び、必要に応じて地域の用語を有効にします。人名や製品名は変換後に原文と照合してください。</p></section>"""),
    "convert-txt": guide("UTF-8のTXTファイルを変換する", "TXTを読み込む", "容量によって、編集画面への読み込みとファイルへの直接変換を使い分けます。", """<section><h2>10 MiBまでの文書</h2><p>UTF-8のTXTを読み込み、原文を確認して変換します。別の文字コードや書式付き文書は先にUTF-8のプレーンテキストとして保存してください。</p></section><section><h2>大きな文書と一括変換</h2><p>ProではMacで1ファイル1 GiB、iPhone・iPadで100 MiBまで直接変換できます。保存先を選んで書き出してください。大きな文書は編集画面に読み込まれず、作業中の原稿は保持されます。MacのProでは一括変換が最大100ファイルまでです。</p></section>"""),
    "mac-shortcuts": guide("Macで選択したテキストを変換する", "ほかのアプリから変換", "編集しているアプリから選択範囲を変換する方法と、置き換えができない場合の確認手順です。", """<section><h2>ショートカットを設定する</h2><p>OpenCCmanの設定で「Convert Selected Text」（選択したテキストを変換）と「Open Selected Text」（選択したテキストを開く）に別々のキーを割り当てます。システム設定の「プライバシーとセキュリティ」でアクセシビリティを許可してください。</p></section><section><h2>選択範囲を確認する</h2><p>編集可能なテキストを選択し、変換のショートカットを押します。処理中に別のアプリへ移動したり、選択範囲やクリップボードを変えたりすると貼り付けが中止されます。ターミナルなどではメインウインドウで原文と結果を確認します。</p></section>"""),
    "about-opencc": guide("OpenCCの仕組み", "OpenCCとは", "OpenCCmanはOpenCCの辞書を使い、端末上で漢字の字体や語句を変換します。", """<section><h2>漢字と語句を変換する辞書</h2><p>同じ文字でも語の中で異なる字体を使うことがあります。OpenCCは文字に加えて辞書にある語句を照合し、指定された地域の表記を選びます。日本語の文章を中国語に翻訳する機能はありません。</p></section><section><h2>変換例を調べる</h2><p><a href="choose-preset.html">プリセットの比較</a>で同じ語の地域差を確認できます。辞書やライセンスは<a href="https://github.com/BYVoid/OpenCC">OpenCCの公式リポジトリ</a>をご覧ください。</p></section>"""),
}

ARTICLES["choose-preset"]["description"] = "字体と地域の用語の違いを、同じ中国語の原文から比べます。"

CHANGELOG = dict(title="更新履歴", description="OpenCCmanの新機能と対応環境。", intro="各バージョンの変更点を紹介します。", releases=[
    dict(id="version-24", version="2.4", use_version24_film=True, date="App Storeで配信中", note="従来の「OpenCC繁体字＋台湾の用語」は「台湾正体字＋台湾の用語」（s2twp）に移行します。「<span lang=zh-Hant>裏</span>」が「<span lang=zh-Hant-TW>裡</span>」になるなど、一部の字形が変わります。", groups=[["新機能", [
        "簡体字・OpenCC繁体字・台湾正体字・香港繁体字の変換元と変換先を指定できます。日本語の旧字体と新字体も相互に変換できます。",
        "16通りの変換設定を無料で比較できます。選択範囲または原稿全体を16 KiBまでプレビューしても、ホーム画面の変換回数は減りません。「変換」を押した場合は通常の回数制限が適用されます。",
        "PNG・JPEG・HEICの画像から中国語や英語の文字を読み取り、認識結果を確認してから原文欄へ送れます。",
        "任意で有効にできる端末内履歴に原文・結果・設定を保存できます。初期設定はオフです。保存期間は7日間で、最大20件、合計10 MiBまで。個別削除と一括削除に対応します。",
        "台湾繁体字・香港繁体字・日本語の表示と、システム言語への追従に対応します。以前から繁体字を選択していた場合は台湾繁体字を引き継ぎます。"]]]),
    dict(id="version-23", version="2.3", date="2026年11月19日公開", groups=[["主な変更", ["原文と結果の差分表示、MacのProでのTXTの一括変換、iPhone・iPadの共有シートからの変換に対応しました。","Macのショートカットで編集可能な選択範囲を置き換える動作を修正しました。"]]]),
    dict(id="version-22", version="2.2", date="2026年11月1日公開", groups=[["主な変更", ["iPhone・iPadのProで、10 MiBを超え100 MiBまでのUTF-8のTXTを直接ファイルに変換できるようになりました。"]]], film=dict(src="openccman-2.2-en", play="2.2の英語版紹介動画を再生", note="バージョン2.2の操作紹介（英語）", load="再生時に読み込み")),
    dict(id="version-21", version="2.1", date="2026年10月1日公開", groups=[["主な変更", ["MacのProで最大1 GiBのTXTの直接変換に対応しました。ショートカットアプリから4つのプリセットを利用できます。"]]]),
    dict(id="version-20", version="2.0", date="2026年9月28日公開", groups=[["主な変更", ["4種類のプリセットを追加しました。Mac・iPadでは原文と結果の上下・左右配置を選べます。"]]]),
], history=dict(id="history", title="以前のバージョン", range="1.0–1.2", items=["1.2で依存ライブラリを更新しました。","1.1でMacのサービスと選択範囲のショートカットを追加しました。","1.0でiPhone・iPad・Macに対応しました。"], link='<a href="https://github.com/gewill/OpenCCman/blob/main/CHANGELOG.md">すべての変更を見る</a>'))
VERTICAL = dict(title="中国語の縦書きカード — OpenCCman", h1="縦書きカード", description="中国語の文章を縦書きに組み、画像として保存します。", lede="文章を貼り付けると、右から左へ縦書きに組めます。句読点の位置を選び、署名や印章を添えてPNGに書き出せます。", auto="収まる最大サイズ", convert='簡体字と繁体字を変換する場合は、先に<a href="/ja/">OpenCCman</a>で変換してから貼り付けてください。', download="PNGをダウンロード", export="PNGに書き出す", failed="書き出せませんでした：{error}", font="書体", fonts={"hand":"霞鹜文楷","serif-sc":"Noto Serif SC","serif-tc":"Noto Serif TC","system":"システムフォント"}, hint="iPhoneでは画像を長押しして「写真に保存」を選択します。", home_link="文章を縦書きカードにする", loading="書体を読み込み中…", nojs="縦書きカードにはJavaScriptが必要です。", overflow="必要な列数は{need}列ですが、収まるのは{cols}列です。文章を短くするか、組み方を調整してください。", paper="用紙", papers=dict(grid="原稿用紙",ink="墨色",paper="和紙"), per="1列の文字数", preview="カードのプレビュー", privacy="入力した文章はこのブラウザ内で組版します。外部には送信されません。", punct="句読点の位置", puncts=dict(cn="中国大陸式・右上",tw="台湾式・中央"), quotes="引用符をかぎ括弧「」『』に変換", result="書き出した画像", result_alt="縦書きカードの画像", samples="例文", scale="画像の幅", seal="印章（4文字まで）", share="共有…", sig="署名", size="縦横比", text="本文", sample_list=[["山居秋暝","空山新雨后，天气晚来秋。\n明月松间照，清泉石上流。","唐 · 王维","摩诘"],["短い文章","夜里下过一场雨，早上的街道还是湿的。","十月 · 记","日常"]])
