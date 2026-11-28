from pathlib import Path
import re

root = Path(__file__).resolve().parents[1] / "public"
ethics = (root / "ethics.html").read_text(encoding="utf-8")
nav = re.search(r'<nav id="site-nav".*?</nav>', ethics, re.S).group(0)

for path in root.glob("*.html"):
    text = path.read_text(encoding="utf-8")
    page = path.name
    nav_local = re.sub(r' aria-current="page"', "", nav)
    nav_local = nav_local.replace(f'href="{page}"', f'href="{page}" aria-current="page"')
    text2, n = re.subn(r'<nav id="site-nav".*?</nav>', nav_local, text, count=1, flags=re.S)
    if n:
        path.write_text(text2, encoding="utf-8")
        print("nav synced", path.name)
    else:
        print("no nav", path.name)
