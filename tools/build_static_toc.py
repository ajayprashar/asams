from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def add_ids_and_toc(path: Path) -> None:
    html = path.read_text(encoding="utf-8")
    article_match = re.search(r'<article class="doc">(.*?)</article>', html, re.S)
    if not article_match:
        print("no article", path.name)
        return

    article = article_match.group(1)
    items = []

    def repl(match: re.Match) -> str:
        label = match.group(1).strip()
        title = match.group(2).strip()
        section_id = slugify(f"{label}-{title}")
        items.append((section_id, f"{label}: {title}"))
        return f'<p class="article-label">{label}</p>\n      <h2 id="{section_id}">{title}</h2>'

    article2, n = re.subn(
        r'<p class="article-label">(.*?)</p>\s*<h2(?:\s+id="[^"]*")?>(.*?)</h2>',
        repl,
        article,
        flags=re.S,
    )
    if not n:
        print("no sections", path.name)
        return

    toc_links = "\n".join(
        f'          <li><a href="#{section_id}">{label}</a></li>' for section_id, label in items
    )
    toc_html = f"""      <aside class="doc-toc" aria-label="On this page">
        <h2>On this page</h2>
        <ol>
{toc_links}
        </ol>
      </aside>"""

    # Replace empty JS toc aside with static one
    html = re.sub(
        r'<aside class="doc-toc" aria-label="On this page">.*?</aside>',
        toc_html,
        html,
        count=1,
        flags=re.S,
    )
    html = html.replace(article_match.group(0), f'<article class="doc">{article2}</article>', 1)
    path.write_text(html, encoding="utf-8")
    print(f"toc built {path.name}: {len(items)} items")


for name in ("constitution.html", "bylaws.html"):
    add_ids_and_toc(PUBLIC / name)
