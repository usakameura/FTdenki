#!/bin/sh
# 全ページを再生成（index.html と service/rouden.html は本文が手書きのため、ヘッダー・フッターのみ更新）
cd "$(dirname "$0")" && python3 works.py && python3 pages.py && python3 pages2.py && python3 pages3.py && python3 sync_shared.py && python3 gen_geo.py && python3 sitemap.py
