# 市町村別の地域ページ（/area/{slug}.html）と対応エリア一覧
import os, sys
from common import *
from areas_data import CITIES, GROUPS, GROUP_TEXT
from works import works_section, sorted_works

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def write(rel, s):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)

SVC_DESC = {
    "rouden": "漏電ブレーカーが落ちる原因を、絶縁抵抗の測定で回路ごとに特定して修理します。",
    "breaker": "ブレーカーがすぐ落ちる、急に停電した。原因を見きわめて復旧と再発防止を行います。",
    "bunden": "古い分電盤の交換、回路の増設、感震ブレーカー付き分電盤への交換に対応します。",
    "youryou": "主幹ブレーカーの見直しや単相3線式への切替など、電気を多く使う暮らしに合わせた工事。",
    "ev": "EV・PHEVの自宅充電用200Vコンセントや充電器を、専用回路から設置します。",
    "reform": "内装・水まわりのリフォームを、照明やコンセントの移設など電気工事とまとめて。",
    "suido": "水漏れ、トイレや排水口のつまり、蛇口・水栓の交換など水まわりのトラブルに対応。",
    "kanban": "店舗・事務所の看板の製作・設置・撤去から、看板照明のLED化まで。",
    "wrapping": "社用車・宣伝カーのラッピング、ロゴや社名を入れる部分施工、はがし作業。",
}

def city_page(name, slug, group, lines, note):
    pre = "../"
    path = f"/area/{slug}.html"
    faqs = [
        (f"{name}まで出張費はかかりますか？", f"{name}への出張費・お見積りは無料です。夜間・早朝の緊急出動は、時間帯やエリアにより緊急出動費用（5,000円〜）がかかる場合があります。"),
        (f"{name}で夜中に漏電・停電が起きたときも来てもらえますか？", "24時間365日ご相談を受け付けています。お電話で症状とご住所をお聞きし、到着の目安をお伝えします。"),
        (f"{name}の賃貸住宅でも依頼できますか？", "ご依頼いただけます。設備の交換や工事が必要な場合は、事前に管理会社や大家さんの承諾が必要になることがあります。"),
    ]
    ld = [breadcrumb_ld([("ホーム", "/"), ("対応エリア", "/area/"), (name, path)]),
          {"@type": "Service", "name": f"{name}の電気工事・漏電修理", "serviceType": "電気工事", "url": DOMAIN + path,
           "provider": business_ref(), "areaServed": {"@type": "City", "name": name}},
          faq_ld(faqs)]
    title = f"{name}の電気工事・漏電修理｜24時間受付・出張費無料｜F&T電気工事"
    desc = f"{name}の電気工事はF&T電気工事へ。漏電調査、ブレーカーが落ちる・停電、分電盤交換、EV充電設備の設置に24時間対応。リフォーム・水まわり・看板・車のラッピングもご相談ください。{name}への出張費・お見積りは無料です。"
    s = head(title, desc, path, pre, ld)
    s += header(pre) + breadcrumb(pre, [("対応エリア", "./"), (name, None)])
    s += "\n<main>" + hero(pre, f"{name}の電気工事・<em>漏電修理</em>は<br>F&amp;T電気工事へ",
        f"{name}で「ブレーカーがすぐ落ちる」「漏電ブレーカーが戻らない」「分電盤を新しくしたい」といったご相談に、24時間365日対応しています。電気工事士がご自宅・店舗へうかがい、原因と料金をご説明してから作業します。",
        badges=("24時間365日受付", f"{name}対応", "出張費・お見積り無料"))
    cards = "\n".join(f'''        <a class="card" href="{pre}service/{k}.html">
          <h3>{n}</h3>
          <p>{SVC_DESC[k]}</p>
          <span class="more">詳しく見る</span>
        </a>''' for k, n in SERVICES)
    s += f'''
  <section>
    <div class="container">
      <div class="sec-head">
        <span class="en">SERVICE</span>
        <h2>{name}で対応している工事・サービス</h2>
      </div>
      <div class="grid grid-3 svc-grid">
{cards}
      </div>
    </div>
  </section>
'''
    line_txt = f"主な鉄道は{lines}です。" if lines else ""
    s += f'''
  <section class="bg-soft">
    <div class="container prose">
      <h2>{name}の対応について</h2>
      <p>{note}{line_txt}</p>
      <p>{GROUP_TEXT[group]}</p>
      <div class="notice info">
        <strong>{name}への出張費は無料です</strong>
        お電話の際に症状とご住所をお聞きし、到着の目安をお伝えします。お見積りにご納得いただけない場合は、お断りいただいても費用はかかりません。
      </div>
      <h2>料金の目安</h2>
''' + price_table([('<a href="../service/breaker.html">ブレーカーのトラブル</a>', "3,300円〜"),
                   ('<a href="../service/rouden.html">漏電調査・修理</a>', "5,500円〜"),
                   ("コンセント・スイッチ交換", "1,100円〜"),
                   ('<a href="../service/bunden.html">分電盤交換</a>', "26,400円〜"),
                   ("出張費・お見積り", "無料")]) + '''      <p class="note">※詳しい調査が必要な場合の調査費用（6,000円〜）や、夜間・早朝の緊急出動費用（5,000円〜）がかかる場合があります。詳しくは<a href="../price.html">料金</a>をご覧ください。</p>
    </div>
  </section>
'''
    s += works_section(pre, sorted_works(lambda w: w["city"] == slug), f"{name}の施工事例")
    s += faq_section(faqs, f"{name}のお客様からよくあるご質問")
    near = [c for c in CITIES if c[2] == group and c[1] != slug]
    links = "\n".join(f'        <a href="{c[1]}.html">{c[0]}</a>' for c in near)
    s += f'''
  <section class="bg-cream">
    <div class="container">
      <div class="sec-head">
        <span class="en">NEARBY</span>
        <h2>{GROUPS[group]}のほかの対応地域</h2>
      </div>
      <div class="related">
{links}
      </div>
      <p style="text-align:center;margin-top:24px"><a class="btn btn-line" href="./">大阪府の対応エリア一覧</a></p>
    </div>
  </section>
'''
    s += cta_box(pre, f"{name}の電気のトラブル、まずはご相談ください") + "</main>\n" + footer(pre)
    write(f"area/{slug}.html", s)

for c in CITIES:
    city_page(*c[:5])

# ---- 対応エリア一覧（市町村ページへのリンク付き）
order = ["osaka", "hokusetsu", "kawachi_n", "kawachi_s", "senshu"]
intro = {
    "osaka": "大阪市内は、北区の事務所からうかがいやすいエリアです。24区すべてに対応しています。",
    "hokusetsu": "豊中市・吹田市・高槻市・茨木市など、住宅地の多い大阪府北部のエリアです。",
    "kawachi_n": "枚方市・寝屋川市・東大阪市・八尾市など、大阪府東部のエリアです。",
    "kawachi_s": "富田林市・河内長野市・松原市・羽曳野市など、大阪府南東部のエリアです。",
    "senshu": "堺市から岬町まで、大阪府南西部の沿岸部を中心としたエリアです。",
}
body = '\n  <section>\n    <div class="container">\n'
for g in order:
    lis = "".join(f'<li><a href="{c[1]}.html">{c[0]}</a></li>' for c in CITIES if c[2] == g)
    body += f'      <div class="area-block">\n        <h2 class="area-h">{GROUPS[g]}</h2>\n        <p>{intro[g]}</p>\n        <ul class="area-list">{lis}</ul>\n      </div>\n'
body += '''      <div class="notice info">
        <strong>出張費は無料です</strong>
        大阪府内であれば、どの市町村でも出張費・お見積りは無料です。夜間・早朝の緊急出動は、時間帯やエリアにより緊急出動費用（5,000円〜）がかかる場合があります。詳しくは<a href="../price.html">料金</a>をご覧ください。
      </div>
    </div>
  </section>
'''
pre = "../"
ld = [breadcrumb_ld([("ホーム", "/"), ("対応エリア", "/area/")])]
s = head("対応エリア｜大阪府全域の電気工事・漏電修理｜F&T電気工事",
         "F&T電気工事の対応エリアは大阪府全域。大阪市、北摂、北河内・中河内、南河内、堺・泉州エリアの43市町村すべてで、漏電調査、ブレーカーのトラブル、分電盤交換、EV充電設備の設置に対応します。",
         "/area/", pre, ld, og_type="website")
s += header(pre) + breadcrumb(pre, [("対応エリア", None)])
s += "\n<main>" + page_head_simple("対応エリア：大阪府全域", "大阪府内の43市町村すべてにうかがいます。出張費・お見積りは無料です。") + body
s += cta_box(pre, "電気のトラブル、まずはご相談ください") + "</main>\n" + footer(pre)
write("area/index.html", s)
print("areas ok", len(CITIES))
