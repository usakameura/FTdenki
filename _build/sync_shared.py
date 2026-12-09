# 手書きページ（index.html・service/rouden.html）のヘッダー・フッターを共通テンプレートにそろえる
import re, os, sys
from common import header, footer
from works import works_section, sorted_works
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
WORKS_BLOCK = {
    "index.html": lambda: works_section("", sorted_works(), "施工事例"),
    "service/rouden.html": lambda: works_section("../", sorted_works(lambda w: w["service"] == "rouden"), "漏電調査・修理の施工事例"),
}
for rel, pre in [("index.html", ""), ("service/rouden.html", "../")]:
    p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read()
    s, n1 = re.subn(r'\n<header class="site-header">.*?</header>\n', lambda m: header(pre), s, flags=re.S)
    s, n2 = re.subn(r'\n<footer class="site-footer">.*\Z', lambda m: footer(pre), s, flags=re.S)
    s, n3 = re.subn(r'<!--works:start-->.*?<!--works:end-->', lambda m: "<!--works:start-->" + WORKS_BLOCK[rel]() + "<!--works:end-->", s, flags=re.S)
    assert n1 == 1 and n2 == 1 and n3 == 1, rel
    open(p, "w", encoding="utf-8").write(s)
print("shared ok")
