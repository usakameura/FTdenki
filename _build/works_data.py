# 施工事例データ
# 1件追加するごとに、下の WORKS に辞書を1つ足して sh _build/build.sh を実行すると、
#   ・施工事例一覧（works.html）
#   ・事例ごとの詳細ページ（works/{id}.html）
#   ・該当するサービスページ・地域ページの「施工事例」欄
# に自動で反映されます。
#
# 画像は assets/img/works/ に置きます（base64で埋め込まず、ファイルとして配信）。
#
# 項目の説明（★は必須）
#   id        ★ URLに使う英数字（例: "2026-12-sakai-rouden"）
#   title     ★ 事例のタイトル（例: "雨の日に漏電ブレーカーが落ちる原因を特定し修理"）
#   service   ★ サービスのキー: rouden / breaker / bunden / youryou / ev / reform / suido / kanban / wrapping
#   city      ★ 市町村のスラッグ（areas_data.py の CITIES の2番目。例: "sakai-shi"）
#   date      ★ 施工年月（例: "2026-12"）
#   building    建物の種類（例: "戸建て住宅" "マンション" "店舗"）
#   images      写真のファイル名のリスト。1枚目が一覧の代表写真（例: ["2026-12-sakai-1.webp", "2026-12-sakai-2.webp"]）
#   captions    写真ごとの説明（images と同じ順番。例: ["施工前", "施工後"]）
#   problem   ★ ご相談内容・症状
#   work      ★ 行った作業
#   result      施工後の状態・お客様の声
#   period      作業時間・工期（例: "約2時間"）
#   price       費用（税込。例: "18,700円"。載せない場合は空）

WORKS = [
]
