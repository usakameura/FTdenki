# F&T電気工事 ホームページ

静的HTMLのサイトです。

## 公開（エックスサーバー）
`README.md`・`vercel.json`・`_build/` 以外のファイルを、フォルダ構成のままアップロードします。

公開前に書き換えるもの
- `send.php` の `$MAIL_TO`（受信先）と `$MAIL_FROM`（送信元）
- 電話番号・メールアドレス・保有資格（赤い点線枠の仮表示）
- ドメイン：`_build/common.py` と `_build/sitemap.py` の `DOMAIN`、`index.html`・`service/rouden.html`・`robots.txt` の `https://example.com`

## ページの生成
`index.html` と `service/rouden.html` は手書き、それ以外は `_build/` のスクリプトで生成しています。
```
sh _build/build.sh
```

## 地名の表示
トップの見出しの「大阪」は `assets/js/geo.js` で閲覧者のおおよその市町村に置き換わります（大阪府内と判定できたときだけ）。
URLに `?area=sakai-shi` のように市町村のスラッグを付けると、その地名を表示します（広告のリンク先などで利用）。

## vercel.json
Vercelのテスト公開用です（検索エンジンに載せない設定）。エックスサーバーでは使いません。
