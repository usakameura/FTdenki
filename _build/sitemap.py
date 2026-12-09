import sys, os
from areas_data import CITIES
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DOMAIN = "https://example.com"
urls = ['/', '/service/rouden.html', '/service/breaker.html', '/service/bunden.html', '/service/youryou.html', '/service/ev.html', '/service/reform.html', '/service/suido.html', '/service/kanban.html', '/service/wrapping.html',
        '/price.html', '/works.html', '/area/'] + [f'/area/{c[1]}.html' for c in CITIES] + ['/faq.html', '/company.html', '/contact.html', '/privacy.html']
from works_data import WORKS
urls += [f"/works/{w['id']}.html" for w in WORKS]
x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    x += f'  <url><loc>{DOMAIN}{u}</loc><lastmod>2026-12-09</lastmod></url>\n'
x += '</urlset>\n'
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(x)
print(len(urls), 'urls')
