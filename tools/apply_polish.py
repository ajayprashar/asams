from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

GROUPS = {
    "about.html": "About",
    "officers.html": "About",
    "berry-award.html": "About",
    "membership.html": "Members",
    "moc.html": "Members",
    "minutes.html": "Resources",
    "ethics.html": "Resources",
    "practice-guidelines.html": "Resources",
    "archive.html": "Resources",
    "constitution.html": "Governance",
    "bylaws.html": "Governance",
}


def nav_for(page: str) -> str:
    active_group = GROUPS.get(page)

    def current(href: str) -> str:
        return ' aria-current="page"' if href == page else ""

    def group(name: str, button_id: str, items: list[tuple[str, str]]) -> str:
        is_active = ' is-active' if active_group == name else ""
        links = "\n".join(
            f'          <a href="{href}"{current(href)}>{label}</a>' for href, label in items
        )
        return f'''        <div class="nav-group{is_active}">
          <button type="button" aria-expanded="false" aria-controls="{button_id}">{name}</button>
          <div class="nav-dropdown" id="{button_id}">
{links}
          </div>
        </div>'''

    home = f'        <a href="index.html"{current("index.html")}>Home</a>'
    about = group(
        "About",
        "nav-about",
        [
            ("about.html", "About the Society"),
            ("officers.html", "Officers"),
            ("berry-award.html", "Berry Award"),
        ],
    )
    members = group(
        "Members",
        "nav-members",
        [
            ("membership.html", "Membership"),
            ("moc.html", "Continuing Certification"),
        ],
    )
    resources = group(
        "Resources",
        "nav-resources",
        [
            ("minutes.html", "Minutes"),
            ("ethics.html", "Ethics"),
            ("practice-guidelines.html", "Practice Guidelines"),
            ("archive.html", "Archive"),
        ],
    )
    governance = group(
        "Governance",
        "nav-governance",
        [
            ("constitution.html", "Constitution"),
            ("bylaws.html", "Bylaws"),
        ],
    )
    return "\n".join([home, about, members, resources, governance])


NAV_RE = re.compile(r'<nav id="site-nav".*?</nav>', re.S)


def replace_nav(html: str, page: str) -> str:
    block = f'''      <nav id="site-nav" class="site-nav" aria-label="Primary">
{nav_for(page)}
      </nav>'''
    return NAV_RE.sub(block, html, count=1)


def wrap_doc_with_toc(html: str) -> str:
    if 'class="doc-layout"' in html:
        return html
    html = html.replace(
        '<article class="doc">',
        '''<div class="doc-layout">
      <aside class="doc-toc" aria-label="On this page">
        <h2>On this page</h2>
        <div data-doc-toc></div>
      </aside>
      <article class="doc">''',
        1,
    )
    html = html.replace(
        "</article>\n  </main>",
        "</article>\n    </div>\n  </main>",
        1,
    )
    return html


def update_index(html: str) -> str:
    html = replace_nav(html, "index.html")
    old_hero = '''      <div class="hero-visual">
        <div class="hero-panel" aria-hidden="true">
          <img class="logo-mark" src="assets/logo.jpg" alt="">
          <img class="plane" src="assets/plane.jpg" alt="">
        </div>
      </div>'''
    new_hero = '''      <div class="hero-visual">
        <div class="hero-panel">
          <img class="hero-photo" src="assets/meeting-ballroom.jpg" alt="ASAMS annual scientific meeting venue">
          <p class="hero-caption">Standards, education, and practice for Aerospace Medicine.</p>
          <img class="logo-mark" src="assets/logo.jpg" alt="ASAMS seal">
        </div>
      </div>'''
    return html.replace(old_hero, new_hero)


for path in PUBLIC.glob("*.html"):
    text = path.read_text(encoding="utf-8")
    if path.name == "index.html":
        text = update_index(text)
    else:
        text = replace_nav(text, path.name)
        if path.name in {"constitution.html", "bylaws.html"}:
            text = wrap_doc_with_toc(text)
    path.write_text(text, encoding="utf-8")
    print("updated", path.name)

print("polish applied")
