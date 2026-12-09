# 料金・FAQ・会社概要・お問い合わせ・プライバシー・対応エリア
import os, sys
from common import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def write(rel, s):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)

def simple_page(rel, path, pre, name, title, desc, h1, lead, body, extra_ld=(), cta=True):
    ld = [breadcrumb_ld([("ホーム", "/"), (name, path)])] + list(extra_ld)
    s = head(title, desc, path, pre, ld, og_type="website")
    s += header(pre) + breadcrumb(pre, [(name, None)])
    s += "\n<main>" + page_head_simple(h1, lead) + body
    if cta:
        s += cta_box(pre, "電気のトラブル、まずはご相談ください")
    s += "</main>\n" + footer(pre)
    write(rel, s)

# ---------------------------------------------------------------- 料金
price_body = '''
  <section>
    <div class="container prose">
      <h2>作業別の料金の目安</h2>
''' + price_table([
    ('<a href="service/breaker.html">ブレーカーのトラブル</a>', "3,300円〜"),
    ('<a href="service/rouden.html">漏電調査・修理</a>', "5,500円〜"),
    ("コンセント・スイッチ交換", "1,100円〜"),
    ("コンセント修理", "5,500円〜"),
    ("照明の修理・交換", "1,100円〜"),
    ("屋外照明の配線交換", "9,900円〜"),
    ('<a href="service/bunden.html">分電盤交換</a>', "26,400円〜"),
    ("アンテナの設置・修理", "1,100円〜"),
    ("エアコン工事", "3,300円〜"),
    ('<a href="service/youryou.html">電気容量変更</a>・<a href="service/ev.html">EV充電設備</a>', "現地調査のうえお見積り"),
    ('<a href="service/reform.html">リフォーム</a>', "現地調査のうえお見積り"),
    ('<a href="service/suido.html">水道工事・水まわり修理</a>', "現地調査のうえお見積り"),
    ('<a href="service/kanban.html">看板の製作・設置</a>', "現地調査のうえお見積り"),
    ('<a href="service/wrapping.html">車のラッピング</a>', "現地調査のうえお見積り"),
]) + '''
      <h2>出張費・お見積り・その他の費用</h2>
''' + price_table([
    ("出張費", "無料"),
    ("お見積り", "無料"),
    ("詳細調査費用（必要な場合のみ・事前にご承諾をいただきます）", "6,000円〜"),
    ("夜間・早朝の緊急出動費用（時間帯・エリアにより）", "5,000円〜"),
]) + '''      <p class="note">※表示の金額は作業の最低料金の目安です。部材費や作業の内容によって変わります。<br>
      ※作業前に必ずお見積りをご提示し、ご納得いただいてから作業を始めます。お見積り後にお断りいただいても費用はかかりません。<br>
      ※作業中に予期しない重大な不具合が見つかった場合や、作業範囲が変わる場合は、その場でご相談します。</p>

      <h2>お支払い方法</h2>
      <p>作業完了後、仕上がりをご確認いただいてから現金でお支払いいただきます。領収書の発行も可能です。</p>

      <h2>キャンセルについて</h2>
      <p>作業日の前日までにご連絡いただければ、キャンセル料はかかりません。当日、スタッフが現地へ向かった後や到着後のお客様のご都合によるキャンセルは、基本料金と電気工事士の稼働経費（1人あたり25,000円）をご請求させていただきます。</p>
    </div>
  </section>
'''
simple_page("price.html", "/price.html", "", "料金",
    "料金表｜漏電調査・ブレーカー・分電盤交換の費用｜大阪のF&T電気工事",
    "F&T電気工事の料金表。ブレーカーのトラブル3,300円〜、漏電調査・修理5,500円〜、分電盤交換26,400円〜（税込）。出張費・お見積り無料。調査費用や夜間の費用、支払い方法、キャンセルについても掲載。",
    "料金のご案内", "出張費・お見積りは無料です。作業前に料金をご説明し、ご納得いただいてから作業を始めます。",
    price_body)

# ---------------------------------------------------------------- FAQ
FAQ_GROUPS = [
    ("ご依頼について", [
        ("夜中でも来てもらえますか？", "はい、24時間365日ご相談を受け付けています。お電話の際に症状とご住所をお聞きし、到着の目安をお伝えします。"),
        ("対応エリアを教えてください。", "大阪府内のすべての市町村に対応しています。大阪市24区のほか、北摂・河内・堺・泉州エリアにもうかがいます。"),
        ("賃貸住宅でも依頼できますか？", "ご依頼いただけます。ただし設備の交換や工事が必要な場合は、事前に管理会社や大家さんの承諾が必要になることがあります。"),
        ("店舗や事務所の電気工事にも対応していますか？", "はい、ご家庭だけでなく店舗・事務所の電気工事もご相談ください。"),
        ("電気工事以外の工事も頼めますか？", "はい、リフォーム（内装・水まわり）、水道工事・水まわりの修理、看板の製作・設置、車のラッピングにも対応しています。電気工事とあわせてまとめてご相談いただけます。"),
    ]),
    ("料金・お支払いについて", [
        ("見積りだけでもお願いできますか？", "はい、出張費・お見積りは無料です（詳しい調査が必要な場合の調査費用を除きます）。作業内容と料金にご納得いただけない場合は、お見積り後にお断りいただいても費用はかかりません。"),
        ("夜間や早朝は料金が変わりますか？", "夜間・早朝の緊急出動は、時間帯やエリアにより緊急出動費用（5,000円〜）がかかる場合があります。お電話の際にご案内します。"),
        ("支払い方法を教えてください。", "作業完了後、仕上がりをご確認いただいてから現金でお支払いいただきます。領収書の発行も可能です。"),
        ("キャンセル料はかかりますか？", "作業日の前日までにご連絡いただければ、キャンセル料はかかりません。当日、スタッフが現地へ向かった後や到着後のお客様のご都合によるキャンセルは、基本料金と電気工事士の稼働経費（1人あたり25,000円）をご請求させていただきます。"),
    ]),
    ("電気のトラブルについて", [
        ("ブレーカーを戻しても、すぐにまた落ちます。", "使っている家電のプラグをすべて抜いてから戻してみてください。それでもすぐ落ちる場合は、配線やコンセントのショート、漏電の可能性があります。繰り返し操作せず、ご連絡ください。"),
        ("漏電ブレーカーが落ちたまま上がりません。", "すべての安全ブレーカー（子ブレーカー）を切ってから漏電ブレーカーを上げ、子ブレーカーを1つずつ入れてみてください。それでも上がらない場合は、無理に操作せずご連絡ください。"),
        ("分電盤はどれくらいで交換したほうがいいですか？", "住宅用分電盤の交換の目安は、一般に設置から13〜15年程度といわれています。漏電ブレーカーが付いていない古い分電盤は、早めの交換をおすすめします。"),
        ("EV充電用のコンセントを付けたいのですが、何が必要ですか？", "200Vを使うための単相3線式の引き込みと、分電盤からの専用回路が必要です。分電盤の写真と駐車場の位置がわかると、ご案内がスムーズです。"),
    ]),
]
faq_body = '\n  <section>\n    <div class="container">\n'
for g, items in FAQ_GROUPS:
    faq_body += f'      <h2 class="faq-group">{g}</h2>\n      <div class="faq">\n'
    for q, a in items:
        faq_body += f'        <details>\n          <summary>{q}</summary>\n          <div class="answer">{a}</div>\n        </details>\n'
    faq_body += '      </div>\n'
faq_body += '      <p style="margin-top:24px">症状ごとの詳しい解説は、<a href="service/rouden.html">漏電調査・修理</a>、<a href="service/breaker.html">ブレーカーが落ちる・停電</a>、<a href="service/bunden.html">分電盤交換</a>、<a href="service/youryou.html">電気容量変更</a>、<a href="service/ev.html">EV充電設備の設置</a>の各ページをご覧ください。</p>\n    </div>\n  </section>\n'
all_faqs = [qa for _, items in FAQ_GROUPS for qa in items]
simple_page("faq.html", "/faq.html", "", "よくある質問",
    "よくある質問｜料金・対応エリア・電気のトラブル｜大阪のF&T電気工事",
    "F&T電気工事へのよくある質問。24時間対応、対応エリア、出張費・見積り、支払い方法、キャンセル、ブレーカーや漏電、分電盤、EV充電についてお答えします。",
    "よくあるご質問", "ご依頼の流れや料金、電気のトラブルについて、よくいただくご質問をまとめました。",
    faq_body, extra_ld=[faq_ld(all_faqs)])

# ---------------------------------------------------------------- 会社概要
company_body = f'''
  <section>
    <div class="container prose">
      <h2>会社概要</h2>
      <table class="company">
        <tr><th>屋号</th><td>F&amp;T電気工事</td></tr>
        <tr><th>所在地</th><td>〒530-0001<br>大阪府大阪市北区梅田1丁目2番2号 大阪駅前第2ビル12-12</td></tr>
        <tr><th>電話番号</th><td>{TEL_TEXT}</td></tr>
        <tr><th>受付時間</th><td>24時間365日</td></tr>
        <tr><th>事業内容</th><td>一般住宅・店舗・事務所の電気工事<br>漏電調査・修理、ブレーカーのトラブル対応、分電盤交換、電気容量変更、EV充電設備の設置、コンセント・スイッチ・照明の交換<br>リフォーム（内装・水まわり）、水道工事・水まわり修理、看板の製作・設置、車のラッピング</td></tr>
        <tr><th>登録</th><td>登録電気工事業者 登録番号 {REG_NO}</td></tr>
        <tr><th>保有資格</th><td><span class="tbd">（資格情報をいただいた後に記載）</span></td></tr>
        <tr><th>対応エリア</th><td>大阪府全域（<a href="area/">対応エリアの一覧</a>）</td></tr>
      </table>

      <h2>所在地</h2>
      <div class="map">
        <iframe src="https://www.google.com/maps?q=%E5%A4%A7%E9%98%AA%E9%A7%85%E5%89%8D%E7%AC%AC2%E3%83%93%E3%83%AB&amp;output=embed" title="F&amp;T電気工事の所在地（大阪駅前第2ビル）" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
      <p>JR大阪駅・各線梅田駅から徒歩圏内の大阪駅前第2ビルにあります。電気工事はお客様のご自宅・店舗へうかがって行います。</p>
    </div>
  </section>
'''
simple_page("company.html", "/company.html", "", "会社概要",
    "会社概要｜F&T電気工事（大阪市北区梅田）",
    "F&T電気工事の会社概要。所在地は大阪市北区梅田の大阪駅前第2ビル。登録電気工事業者（登録番号第156671号）。大阪府全域で漏電調査、ブレーカー、分電盤交換、EV充電設備などの電気工事を行っています。",
    "会社概要", "F&amp;T電気工事は、大阪府全域で電気のトラブル対応と電気工事を行っています。",
    company_body)

# ---------------------------------------------------------------- お問い合わせ
SERVICE_OPTIONS = ["漏電調査・修理", "ブレーカーが落ちる・停電", "分電盤交換", "電気容量変更", "EV充電設備の設置",
                   "コンセント・スイッチ・照明", "リフォーム", "水道工事・水まわり修理", "看板の製作・設置", "車のラッピング", "その他・わからない"]
opts = "\n".join(f'            <option>{o}</option>' for o in SERVICE_OPTIONS)
contact_body = f'''
  <section>
    <div class="container contact-grid">
      <div class="contact-tel">
        <h2>お急ぎの方はお電話で</h2>
        <p class="tel-big"><a href="{TEL_HREF}">{TEL_TEXT}</a></p>
        <p>24時間365日受付。停電や漏電など急ぎのトラブルは、お電話のほうが早く対応できます。</p>
        <div class="notice warn">
          <strong>煙・火花・焦げたにおいがある場合</strong>
          ブレーカーを切り、コンセントや家電に触れずにお電話ください。火や煙が出ているときは119番へ通報してください。
        </div>
      </div>
      <form class="contact-form" action="send.php" method="post">
        <h2>メールでのお問い合わせ</h2>
        <p class="note" style="margin-top:0">内容を確認のうえ、担当者からご連絡します。<span class="req">必須</span>の項目は必ずご入力ください。</p>
        <label>お名前 <span class="req">必須</span>
          <input type="text" name="name" required autocomplete="name">
        </label>
        <label>電話番号 <span class="req">必須</span>
          <input type="tel" name="tel" required autocomplete="tel" inputmode="tel">
        </label>
        <label>メールアドレス
          <input type="email" name="email" autocomplete="email">
        </label>
        <label>作業場所（市区町村） <span class="req">必須</span>
          <input type="text" name="area" required placeholder="例：大阪市北区">
        </label>
        <label>ご相談内容
          <select name="service">
{opts}
          </select>
        </label>
        <label>症状・ご要望 <span class="req">必須</span>
          <textarea name="message" rows="6" required placeholder="例：昨日から漏電ブレーカーが何度も落ちます。雨の日に多い気がします。"></textarea>
        </label>
        <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <label class="agree"><input type="checkbox" name="agree" value="1" required> <span><a href="privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>に同意する</span></label>
        <button class="btn btn-mail" type="submit">送信する</button>
        <p class="form-msg" role="status"></p>
      </form>
    </div>
  </section>
<script>
(function(){{
  var f=document.querySelector('.contact-form'); if(!f) return;
  var p=new URLSearchParams(location.search), m=f.querySelector('.form-msg');
  if(p.get('sent')==='1'){{m.textContent='送信しました。内容を確認のうえ、担当者からご連絡します。';m.className='form-msg ok';}}
  if(p.get('sent')==='0'){{m.textContent='送信できませんでした。お手数ですがお電話でご連絡ください。';m.className='form-msg ng';}}
  if(/\\.vercel\\.app$/.test(location.hostname)){{
    f.addEventListener('submit',function(e){{e.preventDefault();m.textContent='テスト環境のため送信されません（本番サーバーでは送信されます）。';m.className='form-msg ng';}});
  }}
}})();
</script>
'''
simple_page("contact.html", "/contact.html", "", "お問い合わせ",
    "お問い合わせ｜24時間受付・出張見積り無料｜大阪のF&T電気工事",
    "F&T電気工事へのお問い合わせ。漏電、ブレーカー、停電、分電盤交換、EV充電設備など電気のトラブルや工事のご相談をお電話（24時間受付）またはフォームで受け付けています。出張費・お見積り無料。",
    "お問い合わせ", "お電話は24時間365日受付。フォームからは症状やご要望をお送りいただけます。",
    contact_body, cta=False)

# ---------------------------------------------------------------- プライバシー
privacy_body = f'''
  <section>
    <div class="container prose">
      <p>F&amp;T電気工事（以下「当社」）は、お客様の個人情報を次のとおり取り扱います。</p>
      <h2>1. 取得する情報</h2>
      <p>お問い合わせやご依頼の際に、お名前、電話番号、メールアドレス、作業場所の住所、ご相談内容などをお預かりします。</p>
      <h2>2. 利用目的</h2>
      <ul>
        <li>お問い合わせへの回答、お見積り、現地調査・工事日程のご連絡のため</li>
        <li>工事の実施、アフターサービス、ご請求・領収書の発行のため</li>
        <li>法令にもとづく手続き（電力会社への申込みなど工事に必要なものを含む）のため</li>
      </ul>
      <h2>3. 第三者への提供</h2>
      <p>法令にもとづく場合や、人の生命・身体・財産の保護に必要な場合を除き、ご本人の同意なく第三者に提供しません。ただし、工事に必要な範囲で電力会社などへ情報を提供することがあり、その場合は事前にご説明します。</p>
      <h2>4. 安全管理</h2>
      <p>お預かりした個人情報は、漏えい・紛失・改ざんを防ぐよう適切に管理します。</p>
      <h2>5. 開示・訂正・削除のご請求</h2>
      <p>ご本人から個人情報の開示・訂正・利用停止・削除のご請求があった場合は、ご本人であることを確認のうえ、法令にしたがって対応します。</p>
      <h2>6. 地域表示について</h2>
      <p>トップページでは、閲覧している方のおおよその地域（市町村）を表示するために、外部サービス（GeoJS）へIPアドレスを送信して地域を推定しています。推定した地域は表示にのみ使い、当社で保存することはありません。</p>
      <h2>7. アクセス解析について</h2>
      <p>当サイトでは、サイトの改善のためにアクセス解析ツールを利用する場合があります。これらのツールはCookieを使って利用状況を集計しますが、個人を特定する情報は含みません。</p>
      <h2>8. お問い合わせ窓口</h2>
      <p>F&amp;T電気工事<br>〒530-0001 大阪府大阪市北区梅田1丁目2番2号 大阪駅前第2ビル12-12<br>電話：{TEL_TEXT}<br>メール：<span class="tbd">（メールアドレス決定後に記載）</span></p>
      <p class="note">制定日：2026年12月9日</p>
    </div>
  </section>
'''
simple_page("privacy.html", "/privacy.html", "", "プライバシーポリシー",
    "プライバシーポリシー｜F&T電気工事",
    "F&T電気工事のプライバシーポリシー。お問い合わせやご依頼でお預かりする個人情報の利用目的と取り扱いについて。",
    "プライバシーポリシー", "お客様からお預かりする個人情報の取り扱いについて定めています。",
    privacy_body, cta=False)

# ---------------------------------------------------------------- 対応エリア
AREAS = [
    ("大阪市（24区）", "大阪市内は、北区の事務所からうかがいやすいエリアです。マンションや店舗、事務所の電気工事も多く、オフィスや飲食店の電気トラブルにも対応します。",
     "北区 都島区 福島区 此花区 中央区 西区 港区 大正区 天王寺区 浪速区 西淀川区 淀川区 東淀川区 東成区 生野区 旭区 城東区 鶴見区 阿倍野区 住之江区 住吉区 東住吉区 平野区 西成区"),
    ("北摂エリア", "豊中市・吹田市・高槻市・茨木市などの住宅地を中心に、戸建て住宅の分電盤交換やEV充電設備のご相談にも対応します。",
     "豊中市 池田市 吹田市 高槻市 茨木市 箕面市 摂津市 島本町 豊能町 能勢町"),
    ("北河内・中河内エリア", "枚方市・寝屋川市・東大阪市・八尾市など、住宅と工場・店舗が混在するエリアの電気工事に対応します。",
     "守口市 枚方市 寝屋川市 大東市 門真市 四條畷市 交野市 東大阪市 八尾市 柏原市"),
    ("南河内エリア", "富田林市・河内長野市・松原市・羽曳野市など、戸建て住宅の多いエリアです。築年数のたった住宅の漏電調査や分電盤交換もご相談ください。",
     "富田林市 河内長野市 松原市 羽曳野市 藤井寺市 大阪狭山市 太子町 河南町 千早赤阪村"),
    ("堺・泉州エリア", "堺市から岬町まで、大阪府南部の全域に対応します。屋外コンセントや外灯など、雨や潮風の影響を受けやすい設備の点検・交換もお任せください。",
     "堺市 岸和田市 泉大津市 貝塚市 泉佐野市 和泉市 高石市 泉南市 阪南市 忠岡町 熊取町 田尻町 岬町"),
]
area_body = '\n  <section>\n    <div class="container">\n'
for n, d, lst in AREAS:
    lis = "".join(f"<li>{x}</li>" for x in lst.split())
    area_body += f'      <div class="area-block">\n        <h2 class="area-h">{n}</h2>\n        <p>{d}</p>\n        <ul class="area-list">{lis}</ul>\n      </div>\n'
area_body += '''      <div class="notice info">
        <strong>出張費は無料です</strong>
        大阪府内であれば、どの市町村でも出張費・お見積りは無料です。夜間・早朝の緊急出動は、時間帯やエリアにより緊急出動費用（5,000円〜）がかかる場合があります。詳しくは<a href="../price.html">料金</a>をご覧ください。
      </div>
    </div>
  </section>
'''
simple_page("area/index.html", "/area/", "../", "対応エリア",
    "対応エリア｜大阪府全域の電気工事・漏電修理｜F&T電気工事",
    "F&T電気工事の対応エリアは大阪府全域。大阪市24区、北摂、北河内・中河内、南河内、堺・泉州エリアのすべての市町村で、漏電調査、ブレーカーのトラブル、分電盤交換、EV充電設備の設置に対応します。",
    "対応エリア：大阪府全域", "大阪府内のすべての市町村にうかがいます。出張費・お見積りは無料です。",
    area_body)

print("pages2 ok")
