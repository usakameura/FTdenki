# 施工事例の一覧ページ・詳細ページと、他ページに差し込む事例カード
import os, sys
from common import *
from areas_data import CITIES
from works_data import WORKS

CITY = {c[1]: c[0] for c in CITIES}
SVC = dict(SERVICES)
for w in WORKS:
    assert w["service"] in SVC, ("サービスのキーが違います", w["id"], w["service"])
    assert w["city"] in CITY, ("市町村のスラッグが違います", w["id"], w["city"])

def ym(d):
    y, m = d.split("-")
    return f"{y}年{int(m)}月"

def sorted_works(filter_fn=lambda w: True):
    return sorted([w for w in WORKS if filter_fn(w)], key=lambda w: w["date"], reverse=True)

def card(pre, w):
    img = w.get("images") or []
    thumb = (f'<img src="{pre}assets/img/works/{img[0]}" alt="{esc(w["title"])}" width="640" height="480" loading="lazy">'
             if img else '<div class="work-noimg">写真準備中</div>')
    return f'''        <a class="work-card" href="{pre}works/{w["id"]}.html">
          <div class="work-thumb">{thumb}</div>
          <div class="work-body">
            <div class="work-tags"><span>{SVC[w["service"]]}</span><span>{CITY[w["city"]]}</span></div>
            <h3>{esc(w["title"])}</h3>
            <p class="work-date">{ym(w["date"])}</p>
          </div>
        </a>'''

def works_section(pre, items, title, more=True):
    """サービスページ・地域ページに差し込む事例欄（事例がなければ空文字）"""
    if not items:
        return ""
    cards = "\n".join(card(pre, w) for w in items[:6])
    link = f'\n      <p style="text-align:center;margin-top:24px"><a class="btn btn-line" href="{pre}works.html">施工事例をもっと見る</a></p>' if more else ""
    return f'''
  <section>
    <div class="container">
      <div class="sec-head">
        <span class="en">WORKS</span>
        <h2>{title}</h2>
      </div>
      <div class="work-grid">
{cards}
      </div>{link}
    </div>
  </section>
'''

def build(OUT):
    def write(rel, s):
        path = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(s)

    # ---- 一覧
    pre = ""
    used = [k for k, _ in SERVICES if any(w["service"] == k for w in WORKS)]
    if WORKS:
        chips = '<button type="button" class="chip on" data-f="all">すべて</button>' + "".join(
            f'<button type="button" class="chip" data-f="{k}">{SVC[k]}</button>' for k in used)
        cards = "\n".join(card(pre, w).replace('<a class="work-card"', f'<a class="work-card" data-s="{w["service"]}"') for w in sorted_works())
        listing = f'''      <div class="chips" role="group" aria-label="サービスで絞り込み">{chips}</div>
      <div class="work-grid" id="work-list">
{cards}
      </div>
<script>
(function(){{
  var chips=document.querySelectorAll('.chips .chip'),cards=document.querySelectorAll('#work-list .work-card');
  chips.forEach(function(c){{c.addEventListener('click',function(){{
    chips.forEach(function(x){{x.classList.toggle('on',x===c);}});
    var f=c.getAttribute('data-f');
    cards.forEach(function(k){{k.style.display=(f==='all'||k.getAttribute('data-s')===f)?'':'none';}});
  }});}});
}})();
</script>
'''
    else:
        listing = '''      <div class="work-empty">
        <p class="tbd">施工事例は写真と内容をいただいた後に掲載します（この枠は公開前に事例が入ると自動で消えます）</p>
        <p>漏電調査、分電盤交換、EV充電設備の設置、リフォーム、看板、車のラッピングなど、F&amp;T電気工事が手がけた工事の事例を、写真とあわせてご紹介します。</p>
      </div>
'''
    body = f'''
  <section>
    <div class="container">
{listing}    </div>
  </section>
'''
    ld = [breadcrumb_ld([("ホーム", "/"), ("施工事例", "/works.html")])]
    s = head("施工事例｜大阪府全域の電気工事・リフォーム・看板｜F&T電気工事",
             "F&T電気工事の施工事例。大阪府内で行った漏電調査・修理、ブレーカーのトラブル、分電盤交換、EV充電設備の設置、リフォーム、水まわり、看板、車のラッピングの事例を写真付きでご紹介します。",
             "/works.html", pre, ld, og_type="website")
    s += header(pre) + breadcrumb(pre, [("施工事例", None)])
    s += "\n<main>" + page_head_simple("施工事例", "大阪府内で手がけた工事の事例を、写真とあわせてご紹介します。") + body
    s += cta_box(pre, "同じようなお困りごと、まずはご相談ください") + "</main>\n" + footer(pre)
    write("works.html", s)

    # ---- 詳細
    pre = "../"
    for w in WORKS:
        path = f'/works/{w["id"]}.html'
        city, svc = CITY[w["city"]], SVC[w["service"]]
        imgs = w.get("images") or []
        caps = w.get("captions") or []
        gallery = ""
        if imgs:
            figs = "\n".join(
                f'        <figure><img src="../assets/img/works/{f}" alt="{esc(w["title"])}{("（" + caps[i] + "）") if i < len(caps) and caps[i] else ""}" width="640" height="480" loading="{"eager" if i == 0 else "lazy"}">'
                + (f'<figcaption>{caps[i]}</figcaption>' if i < len(caps) and caps[i] else "") + '</figure>'
                for i, f in enumerate(imgs))
            gallery = f'      <div class="work-gallery">\n{figs}\n      </div>\n'
        rows = [("施工場所", f'<a href="../area/{w["city"]}.html">{city}</a>'), ("工事内容", f'<a href="../service/{w["service"]}.html">{svc}</a>'),
                ("施工時期", ym(w["date"]))]
        if w.get("building"): rows.append(("建物", w["building"]))
        if w.get("period"): rows.append(("作業時間", w["period"]))
        if w.get("price"): rows.append(("費用（税込）", w["price"]))
        table = "\n".join(f"        <tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows)
        result = f'\n      <h2>施工後</h2>\n      <p>{w["result"]}</p>' if w.get("result") else ""
        body = f'''
  <section>
    <div class="container prose">
{gallery}      <table class="company">
{table}
      </table>
      <h2>ご相談内容</h2>
      <p>{w["problem"]}</p>
      <h2>行った作業</h2>
      <p>{w["work"]}</p>{result}
      <p style="margin-top:24px"><a href="../service/{w["service"]}.html">{svc}について詳しく見る</a>／<a href="../area/{w["city"]}.html">{city}の対応について見る</a></p>
    </div>
  </section>
'''
        others = sorted_works(lambda x: x["id"] != w["id"] and (x["service"] == w["service"] or x["city"] == w["city"]))
        ld = [breadcrumb_ld([("ホーム", "/"), ("施工事例", "/works.html"), (w["title"], path)])]
        s = head(f'{w["title"]}｜{city}の{svc}の施工事例｜F&T電気工事',
                 f'{city}で行った{svc}の施工事例。{w["problem"][:60]}',
                 path, pre, ld)
        s += header(pre) + breadcrumb(pre, [("施工事例", "../works.html"), (esc(w["title"]), None)])
        s += "\n<main>" + page_head_simple(esc(w["title"]), f"{city}・{svc}・{ym(w['date'])}") + body
        s += works_section(pre, others, "関連する施工事例")
        s += cta_box(pre, "同じようなお困りごと、まずはご相談ください") + "</main>\n" + footer(pre)
        write(f'works/{w["id"]}.html', s)
    print("works ok", len(WORKS))

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
