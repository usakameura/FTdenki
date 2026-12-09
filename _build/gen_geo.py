# 閲覧者の地域名をトップの見出しに表示するスクリプトを生成
import json, sys, os
from areas_data import CITIES
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
import re
def norm(s):
    s = re.sub(r"[^a-z]", "", s.lower())
    while True:
        t = re.sub(r"(shi|cho|machi|mura|city|town|village)$", "", s)
        if t == s or not t:
            return s
        s = t
m = {}
for name, slug, *_rest, aliases in CITIES:
    for a in aliases + [slug]:
        k = norm(a)
        assert m.get(k, name) == name, (k, name)
        m[k] = name
slugs = {slug: name for name, slug, *_ in CITIES}
js = """// 閲覧者のおおよその地域（大阪府内の市町村）を見出しに表示する
// ・URLに ?area=sakai-shi のように付いていればそれを優先（広告のリンク先などで利用）
// ・なければIPアドレスからおおよその市町村を推定（get.geojs.io）
// ・大阪府内と判定できない／失敗した場合はHTMLの初期表示（大阪／大阪府）のまま
// ・data-geo を付けた要素すべてを置き換える
(function () {
  var els = document.querySelectorAll('[data-geo]');
  if (!els.length) return;
  var ALIAS = %s;
  var SLUG = %s;
  function norm(s) {
    s = String(s || '').normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase()
      .replace(/[^a-z]/g, '');
    for (;;) { var t = s.replace(/(shi|cho|machi|mura|city|town|village)$/, ''); if (t === s || !t) return s; s = t; }
  }
  function show(name) { if (name) for (var i = 0; i < els.length; i++) els[i].textContent = name; }
  try {
    var p = new URLSearchParams(location.search).get('area');
    if (p && SLUG[p]) { show(SLUG[p]); return; }
  } catch (e) {}
  var cached = null;
  try { cached = sessionStorage.getItem('ft_geo'); } catch (e) {}
  if (cached !== null) { show(cached); return; }
  if (!window.fetch) return;
  var ctrl = window.AbortController ? new AbortController() : null;
  var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 3000);
  fetch('https://get.geojs.io/v1/ip/geo.json', ctrl ? { signal: ctrl.signal } : {})
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (d) {
      clearTimeout(timer);
      var name = '';
      if (d && d.country_code === 'JP' && norm(d.region).indexOf('osaka') === 0) {
        name = ALIAS[norm(d.city)] || '';
      }
      try { sessionStorage.setItem('ft_geo', name); } catch (e) {}
      show(name);
    })
    .catch(function () { clearTimeout(timer); });
})();
""" % (json.dumps(m, ensure_ascii=False), json.dumps(slugs, ensure_ascii=False))
open(os.path.join(OUT, "assets/js/geo.js"), "w", encoding="utf-8").write(js)
print(len(m), "aliases")
