#!/bin/sh
# 全ページを再生成（index.html と service/rouden.html は手書きのため対象外）
cd "$(dirname "$0")" && python3 pages.py && python3 pages2.py && python3 pages3.py && python3 gen_geo.py && python3 sitemap.py
