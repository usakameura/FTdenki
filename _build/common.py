# F&T電気工事 サイト生成用の共通パーツ
import json, html

DOMAIN = "https://example.com"   # 本番ドメイン決定後にここを書き換えて再生成
TEL_HREF = "tel:0000000000"
TEL_TEXT = '<span class="tbd">000-0000-0000</span>'
REG_NO = "第156671号"

def esc(s):
    return html.escape(s, quote=True)

def jsonld(objs):
    data = {"@context": "https://schema.org", "@graph": objs}
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2) + '\n</script>'

def business_ref():
    return {"@type": "Electrician", "@id": DOMAIN + "/#business", "name": "F&T電気工事", "url": DOMAIN + "/"}

def breadcrumb_ld(items):
    # items: [(name, path)]  path は "/" 始まり
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(items)]}

def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def service_ld(name, path):
    return {"@type": "Service", "name": name, "serviceType": name, "url": DOMAIN + path,
            "provider": business_ref(), "areaServed": {"@type": "AdministrativeArea", "name": "大阪府"}}

def head(title, desc, path, pre, ld, og_type="article"):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="F&amp;T電気工事">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/assets/img/logo-512.png">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{pre}favicon.ico" sizes="any">
<link rel="icon" href="{pre}assets/img/favicon-48.png" type="image/png">
<link rel="apple-touch-icon" href="{pre}assets/img/apple-touch-icon.png">
<link rel="stylesheet" href="{pre}assets/css/style.css">
{jsonld(ld)}
<script src="{pre}assets/js/main.js" defer></script>
</head>
<body>
'''

def nav_items(pre, indent):
    return "\n".join(f'{indent}<li><a href="{pre}service/{k}.html">{n}</a></li>' for k, n in SERVICES)

def header(pre):
    gsub = nav_items(pre, "            ")
    spsub = nav_items(pre, "      ")
    return f'''
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{pre or './'}">
      <img src="{pre}assets/img/logo.webp" alt="F&amp;T電気工事 ロゴ" width="48" height="48">
      <span>F&amp;T電気工事<small>大阪府全域・24時間受付</small></span>
    </a>
    <nav class="gnav" aria-label="メインメニュー">
      <ul>
        <li class="has-sub"><a href="{pre or './'}#service">サービス</a>
          <ul class="sub">
{gsub}
          </ul>
        </li>
        <li><a href="{pre}works.html">施工事例</a></li>
        <li><a href="{pre}price.html">料金</a></li>
        <li><a href="{pre}area/">対応エリア</a></li>
        <li><a href="{pre}faq.html">よくある質問</a></li>
        <li><a href="{pre}company.html">会社概要</a></li>
      </ul>
    </nav>
    <div class="header-tel">
      <a href="{TEL_HREF}">{TEL_TEXT}</a>
      <span>24時間365日受付</span>
    </div>
    <button class="menu-btn" type="button" aria-label="メニューを開く" aria-expanded="false" aria-controls="sp-nav"><span></span><span></span><span></span></button>
  </div>
  <nav id="sp-nav" class="sp-nav" aria-label="スマホメニュー">
    <ul>
      <li class="sp-label">サービス</li>
{spsub}
      <li class="sp-label">ご案内</li>
      <li><a href="{pre}works.html">施工事例</a></li>
      <li><a href="{pre}price.html">料金</a></li>
      <li><a href="{pre}area/">対応エリア</a></li>
      <li><a href="{pre}faq.html">よくある質問</a></li>
      <li><a href="{pre}company.html">会社概要</a></li>
      <li><a href="{pre}contact.html">お問い合わせ</a></li>
    </ul>
    <div class="sp-nav-tel"><a href="{TEL_HREF}">📞 電話で相談（24時間受付）</a></div>
  </nav>
</header>
'''

def breadcrumb(pre, items):
    # items: [(name, href or None)]
    lis = [f'      <li><a href="{pre or "./"}">ホーム</a></li>']
    for n, h in items:
        lis.append(f'      <li><a href="{h}">{n}</a></li>' if h else f'      <li aria-current="page">{n}</li>')
    return '''
<nav class="breadcrumb" aria-label="パンくずリスト">
  <div class="container">
    <ol>
''' + "\n".join(lis) + '''
    </ol>
  </div>
</nav>
'''

def hero(pre, h1, lead, badges=("24時間365日受付", "大阪府全域対応")):
    b = "\n".join(f'          <span class="badge{" yellow" if i == 0 else ""}">{x}</span>' for i, x in enumerate(badges))
    return f'''
  <section class="hero">
    <div class="container hero-inner">
      <div>
        <div class="hero-badges">
{b}
        </div>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
        <div class="cta-row">
          <a class="btn btn-tel" href="{TEL_HREF}">📞 電話で相談する<small>24時間受付</small></a>
          <a class="btn btn-mail" href="{pre}contact.html">✉ メールで問い合わせ<small>出張費・お見積り無料</small></a>
        </div>
      </div>
      <div class="hero-visual">
        <img src="{pre}assets/img/logo.webp" alt="F&amp;T電気工事" width="240" height="240">
      </div>
    </div>
  </section>
'''

def page_head_simple(h1, lead):
    return f'''
  <section class="page-head">
    <div class="container">
      <h1>{h1}</h1>
      <p>{lead}</p>
    </div>
  </section>
'''

def toc(items):
    return '      <div class="toc">\n        <p>このページの内容</p>\n        <ol>\n' + "\n".join(
        f'          <li><a href="#{i}">{t}</a></li>' for i, t in items) + '\n        </ol>\n      </div>\n'

def price_table(rows, link_pre=None):
    trs = "\n".join(f'            <tr><td>{a}</td><td class="yen">{b}</td></tr>' for a, b in rows)
    return f'''      <div class="table-wrap">
        <table class="price">
          <thead><tr><th>作業内容</th><th>料金（税込）</th></tr></thead>
          <tbody>
{trs}
          </tbody>
        </table>
      </div>
'''

PRICE_NOTES = '''      <p class="note">※トラブルの内容により詳しい調査が必要な場合は、調査費用（6,000円〜）がかかります。調査の前に必ずご説明し、ご承諾をいただいてから行います。<br>
      ※夜間・早朝の緊急出動は、時間帯やエリアにより緊急出動費用（5,000円〜）がかかる場合があります。<br>
      ※作業中に予期しない重大な不具合が見つかった場合や、作業範囲が変わる場合は、その場でご相談します。<br>
      ※お見積りにご納得いただけない場合はお断りいただけます。その場合、費用はかかりません。<br>
      ※お支払いは作業完了・仕上がりをご確認いただいた後に、現金でお願いしております。領収書の発行も可能です。</p>
'''

def steps(items):
    return '      <ol class="steps">\n' + "\n".join(
        f'        <li><strong>{t}</strong>{d}</li>' for t, d in items) + '\n      </ol>\n'

def faq_section(faqs, title="よくあるご質問"):
    ds = "\n".join(f'''        <details>
          <summary>{q}</summary>
          <div class="answer">{a}</div>
        </details>''' for q, a in faqs)
    return f'''
  <section id="faq" class="bg-soft">
    <div class="container">
      <div class="sec-head">
        <span class="en">FAQ</span>
        <h2>{title}</h2>
      </div>
      <div class="faq">
{ds}
      </div>
    </div>
  </section>
'''

def area_band(pre, title):
    return f'''
  <section>
    <div class="container">
      <div class="sec-head">
        <span class="en">AREA</span>
        <h2>{title}</h2>
        <p>大阪市24区をはじめ、北摂・河内・堺・泉州エリアまで府内すべての市町村にうかがいます。</p>
      </div>
      <p style="text-align:center"><a class="btn btn-line" href="{pre}area/">対応エリアの一覧を見る</a></p>
    </div>
  </section>
'''

SERVICES = [("rouden", "漏電調査・修理"), ("breaker", "ブレーカーが落ちる・停電"), ("bunden", "分電盤交換"),
            ("youryou", "電気容量変更"), ("ev", "EV充電設備の設置"),
            ("reform", "リフォーム"), ("suido", "水道工事・水まわり修理"), ("kanban", "看板の製作・設置"), ("wrapping", "車のラッピング")]

def related(pre, exclude):
    links = "\n".join(f'        <a href="{pre}service/{k}.html">{n}</a>' for k, n in SERVICES if k != exclude)
    return f'''
  <section class="bg-cream">
    <div class="container">
      <div class="sec-head">
        <span class="en">RELATED</span>
        <h2>関連するサービス</h2>
      </div>
      <div class="related">
{links}
      </div>
    </div>
  </section>
'''

def cta_box(pre, title):
    return f'''
  <section>
    <div class="container">
      <div class="cta-box">
        <h2>{title}</h2>
        <p>24時間365日受付・大阪府全域対応・出張費／お見積り無料</p>
        <div class="cta-row">
          <a class="btn btn-tel" href="{TEL_HREF}"><span>📞 {TEL_TEXT}</span></a>
          <a class="btn btn-mail" href="{pre}contact.html">✉ メールで問い合わせ</a>
        </div>
      </div>
    </div>
  </section>
'''

def footer(pre):
    svc = "\n".join(f'        <li><a href="{pre}service/{k}.html">{n}</a></li>' for k, n in SERVICES)
    return f'''
<footer class="site-footer">
  <div class="container footer-grid">
    <div>
      <div class="footer-brand">
        <img src="{pre}assets/img/logo.webp" alt="" width="56" height="56" loading="lazy">
        <strong>F&amp;T電気工事</strong>
      </div>
      <p>〒530-0001<br>大阪府大阪市北区梅田1丁目2番2号<br>大阪駅前第2ビル12-12</p>
      <p>TEL：{TEL_TEXT}（24時間受付）</p>
      <p>登録電気工事業者 登録番号 {REG_NO}</p>
    </div>
    <div>
      <h4>サービス</h4>
      <ul>
{svc}
      </ul>
    </div>
    <div>
      <h4>ご案内</h4>
      <ul>
        <li><a href="{pre}works.html">施工事例</a></li>
        <li><a href="{pre}price.html">料金</a></li>
        <li><a href="{pre}area/">対応エリア</a></li>
        <li><a href="{pre}faq.html">よくある質問</a></li>
        <li><a href="{pre}company.html">会社概要</a></li>
        <li><a href="{pre}contact.html">お問い合わせ</a></li>
        <li><a href="{pre}privacy.html">プライバシーポリシー</a></li>
      </ul>
    </div>
  </div>
  <p class="copyright">&copy; F&amp;T電気工事</p>
</footer>

<div class="sp-cta">
  <a class="tel" href="{TEL_HREF}">📞 電話で相談<small>24時間受付</small></a>
  <a class="mail" href="{pre}contact.html">✉ メール相談<small>お見積り無料</small></a>
</div>
</body>
</html>
'''
