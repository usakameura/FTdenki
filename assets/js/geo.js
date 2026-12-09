// 閲覧者のおおよその地域（大阪府内の市町村）を見出しに表示する
// ・URLに ?area=sakai-shi のように付いていればそれを優先（広告のリンク先などで利用）
// ・なければIPアドレスからおおよその市町村を推定（get.geojs.io）
// ・大阪府内と判定できない／失敗した場合はHTMLの初期表示（大阪／大阪府）のまま
// ・data-geo を付けた要素すべてを置き換える
(function () {
  var els = document.querySelectorAll('[data-geo]');
  if (!els.length) return;
  var ALIAS = {"osaka": "大阪市", "sakai": "堺市", "kishiwada": "岸和田市", "toyonaka": "豊中市", "ikeda": "池田市", "suita": "吹田市", "izumiotsu": "泉大津市", "takatsuki": "高槻市", "kaizuka": "貝塚市", "moriguchi": "守口市", "hirakata": "枚方市", "ibaraki": "茨木市", "yao": "八尾市", "izumisano": "泉佐野市", "tondabaya": "富田林市", "neyagawa": "寝屋川市", "kawachinagano": "河内長野市", "matsubara": "松原市", "daito": "大東市", "izumi": "和泉市", "minoh": "箕面市", "mino": "箕面市", "minoo": "箕面市", "kashiwara": "柏原市", "habikino": "羽曳野市", "kadoma": "門真市", "settsu": "摂津市", "takai": "高石市", "fujiidera": "藤井寺市", "higashiosaka": "東大阪市", "sennan": "泉南市", "shijonawate": "四條畷市", "katano": "交野市", "osakasayama": "大阪狭山市", "sayama": "大阪狭山市", "hannan": "阪南市", "shimamoto": "島本町", "toyono": "豊能町", "nose": "能勢町", "tadaoka": "忠岡町", "kumatori": "熊取町", "tajiri": "田尻町", "misaki": "岬町", "tai": "太子町", "kanan": "河南町", "chihayaakasaka": "千早赤阪村"};
  var SLUG = {"osaka-shi": "大阪市", "sakai-shi": "堺市", "kishiwada-shi": "岸和田市", "toyonaka-shi": "豊中市", "ikeda-shi": "池田市", "suita-shi": "吹田市", "izumiotsu-shi": "泉大津市", "takatsuki-shi": "高槻市", "kaizuka-shi": "貝塚市", "moriguchi-shi": "守口市", "hirakata-shi": "枚方市", "ibaraki-shi": "茨木市", "yao-shi": "八尾市", "izumisano-shi": "泉佐野市", "tondabayashi-shi": "富田林市", "neyagawa-shi": "寝屋川市", "kawachinagano-shi": "河内長野市", "matsubara-shi": "松原市", "daito-shi": "大東市", "izumi-shi": "和泉市", "minoh-shi": "箕面市", "kashiwara-shi": "柏原市", "habikino-shi": "羽曳野市", "kadoma-shi": "門真市", "settsu-shi": "摂津市", "takaishi-shi": "高石市", "fujiidera-shi": "藤井寺市", "higashiosaka-shi": "東大阪市", "sennan-shi": "泉南市", "shijonawate-shi": "四條畷市", "katano-shi": "交野市", "osakasayama-shi": "大阪狭山市", "hannan-shi": "阪南市", "shimamoto-cho": "島本町", "toyono-cho": "豊能町", "nose-cho": "能勢町", "tadaoka-cho": "忠岡町", "kumatori-cho": "熊取町", "tajiri-cho": "田尻町", "misaki-cho": "岬町", "taishi-cho": "太子町", "kanan-cho": "河南町", "chihayaakasaka-mura": "千早赤阪村"};
  function norm(s) {
    s = String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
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
