from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.write_text(content.lstrip("\n"), encoding="utf-8")
    print(f"wrote {rel} ({path.stat().st_size} bytes)")


NAV_ITEMS = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("officers.html", "Officers"),
    ("berry-award.html", "Berry Award"),
    ("membership.html", "Membership"),
    ("minutes.html", "Minutes"),
    ("ethics.html", "Ethics"),
    ("practice-guidelines.html", "Guidelines"),
    ("moc.html", "MOC"),
    ("constitution.html", "Constitution"),
    ("bylaws.html", "Bylaws"),
    ("archive.html", "Archive"),
]


def nav(current: str) -> str:
    lines = []
    for href, label in NAV_ITEMS:
        if href == current:
            lines.append(f'        <a href="{href}" aria-current="page">{label}</a>')
        else:
            lines.append(f'        <a href="{href}">{label}</a>')
    return "\n".join(lines)


def page(
    title: str,
    current: str,
    eyebrow: str,
    heading: str,
    lead: str,
    body: str,
    footer_right: str = '<a href="index.html">Home</a>',
) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="nav-wrap">
      <a class="brand" href="index.html">
        <img src="assets/logo.jpg" alt="ASAMS seal">
        <span class="brand-text"><strong>ASAMS</strong><span>American Society of Aerospace Medicine Specialists</span></span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
      <nav id="site-nav" class="site-nav" aria-label="Primary">
{nav(current)}
      </nav>
    </div>
  </header>

  <main id="main">
    <header class="page-hero">
      <p class="eyebrow">{eyebrow}</p>
      <h1>{heading}</h1>
      <p>{lead}</p>
    </header>

    <article class="doc">
{body}
    </article>
  </main>

  <footer class="site-footer">
    <div class="footer-inner">
      <div><strong>ASAMS</strong><br>American Society of Aerospace Medicine Specialists</div>
      <div>{footer_right}</div>
    </div>
  </footer>
  <script src="js/main.js"></script>
</body>
</html>
"""


write(
    "public/ethics.html",
    page(
        "Ethics — ASAMS",
        "ethics.html",
        "Professional standards",
        "Ethics",
        "Guidelines, expert witness guidance, and AsMA ethics panel presentations — hosted locally in this rebuild.",
        """      <h2>Current guidance</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="docs/ASAM_Ethics_Guidelines_2026b.pdf" target="_blank" rel="noopener">ASAMS Ethical Guidelines</a><span>PDF · mirrored locally</span></div>
        <div class="doc-item"><a href="docs/ASAM_Expert_Witness_Position_2026b.pdf" target="_blank" rel="noopener">ASAMS Expert Witness Position</a><span>PDF · mirrored locally</span></div>
      </div>

      <h2>AsMA Ethics Panel presentations</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="docs/Aeromedical_Ethics_Panel_2026.pdf" target="_blank" rel="noopener">Aeromedical Ethics Panel 2026</a></div>
        <div class="doc-item"><a href="docs/Aeromedical_Ethics_Panel_2025.pdf" target="_blank" rel="noopener">Aeromedical Ethics Panel 2025</a></div>
        <div class="doc-item"><a href="docs/Aeromedical_Ethics_Panel_2024.pdf" target="_blank" rel="noopener">Aeromedical Ethics Panel 2024</a></div>
        <div class="doc-item"><a href="docs/Aeromedical_Ethics_Panel_2023.pdf" target="_blank" rel="noopener">Aeromedical Ethics Panel 2023</a></div>
      </div>

      <h2>Archive</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="docs/ASAM_Ethics_Guidelines_2012.pdf" target="_blank" rel="noopener">ASAMS Ethics Guidelines 2012</a></div>
        <div class="doc-item"><a href="docs/ASAM_Expert_Witness_Position_2012.pdf" target="_blank" rel="noopener">ASAMS Expert Witness Position 2012</a></div>
      </div>""",
    ),
)

write(
    "public/minutes.html",
    page(
        "Minutes — ASAMS",
        "minutes.html",
        "Documents",
        "Minutes &amp; executive documents",
        "Recent meeting minutes, agendas, and reports from the ASAMS document store.",
        """      <div class="note">
        <strong>Legacy host login required.</strong>
        These PDFs live under <code>asams.org/secure/</code>, which returns HTTP 401 without Basic Auth.
        They could not be mirrored automatically. Once Robert provides local copies, place them in
        <code>public/docs/</code> and update the links here.
      </div>

      <h2>2025</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2025/ASAMS_Annual_Meeting_20250604_Agenda.pdf" target="_blank" rel="noopener">ASAMS Annual Meeting 2025 — Agenda</a><span>Legacy secure host</span></div>
      </div>

      <h2>2024</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2024/ASAMS_Annual_Meeting_20240506_Minutes_DRAFT.pdf" target="_blank" rel="noopener">ASAMS Annual Meeting 2024 — Minutes (DRAFT)</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2024/ASAMS_BOG_Meeting_Minutes_20241105.pdf" target="_blank" rel="noopener">ASAMS BOG Meeting 2024 — Minutes</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2024/ASAMS_Membership_Report_20241105.pdf" target="_blank" rel="noopener">ASAMS Membership Report 2024</a><span>Legacy secure host</span></div>
      </div>

      <h2>2023</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2023/ASAMS_Annual_Meeting_2023_Minutes_May_(2023-05-24)v2rd" target="_blank" rel="noopener">ASAMS Annual Meeting 2023 — Minutes</a><span>Legacy secure host</span></div>
      </div>

      <h2>2022</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2022/ASAMS_Report_to_Council_2022May.pdf" target="_blank" rel="noopener">ASAMS Report to Council 2022</a><span>Legacy secure host</span></div>
      </div>

      <h2>2021</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2021/ASAMS_BOG_Meeting_2021_Minutes_2021-09-01.pdf" target="_blank" rel="noopener">ASAMS BOG Meeting 2021 — Minutes</a><span>Legacy secure host · source HTML also labeled this URL as Report to Council</span></div>
      </div>

      <p>Older materials are listed on the <a href="archive.html">Archive</a> page.</p>""",
    ),
)

write(
    "public/archive.html",
    page(
        "Archive — ASAMS",
        "archive.html",
        "History",
        "Archive",
        "Historical meeting materials, reports, and society reference documents.",
        """      <h2>Reference lists (mirrored locally)</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="docs/Past_Meetings_2026Jul.pdf" target="_blank" rel="noopener">Historical Meetings</a><span>PDF · local</span></div>
        <div class="doc-item"><a href="docs/ASAMS_Past_Presidents_2026Jul.pdf" target="_blank" rel="noopener">ASAMS Past Presidents</a><span>PDF · local</span></div>
      </div>

      <div class="note">
        <strong>Secure archive PDFs</strong> under <code>asams.org/secure/</code> require legacy host credentials (HTTP 401) and could not be mirrored.
        Newsletter PDFs linked on the old site currently return 404.
      </div>

      <h2>2010</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2010/ASAMS_Annual_Meeting_2010_Agenda_draft.pdf" target="_blank" rel="noopener">ASAMS Annual Meeting 2010 — Agenda (draft)</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2010/ASAMS_NomCmte_Report_2010.pdf" target="_blank" rel="noopener">ASAMS Nomination Committee Report 2010</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2010/ASAMS_WebCmte_Report_2010.pdf" target="_blank" rel="noopener">ASAMS Web Committee Report 2010</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2010/Report_of_Aeromedical_Research_Committee_2010Apr.pdf" target="_blank" rel="noopener">Report of Aeromedical Research Committee 2010</a><span>Legacy secure host</span></div>
      </div>

      <h2>2009</h2>
      <ul>
        <li>ASAMS Annual Meeting 2009 — Agenda / open items <em>(listed on legacy site; no direct PDF URL discovered)</em></li>
        <li>ASAMS Council Note 2009</li>
        <li>ASAMS Report to Council 2009</li>
      </ul>

      <h2>2008</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2008/ASAMS_Report_to_Council_2008Oct.pdf" target="_blank" rel="noopener">ASAMS Report to Council 2008</a><span>Legacy secure host</span></div>
      </div>

      <h2>2007</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.asams.org/secure/2007/ASAMS_Annual_Meeting_2007_Agenda_May.pdf" target="_blank" rel="noopener">ASAMS Annual Meeting 2007 — Agenda</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2007/ASAMS_Annual_Meeting_2007_Minutes_May.pdf" target="_blank" rel="noopener">ASAMS Annual Meeting 2007 — Minutes</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2007/ASAMS_BOG_Meeting_2007_Minutes_May.pdf" target="_blank" rel="noopener">ASAMS BOG Meeting 2007 — Minutes</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2007/ASAMS_Secretary_Report_2007.pdf" target="_blank" rel="noopener">ASAMS Secretary Report 2007</a><span>Legacy secure host</span></div>
        <div class="doc-item"><a href="https://www.asams.org/secure/2007/ASAMS_Report_to_Council_2007May." target="_blank" rel="noopener">ASAMS Report to Council 2007</a><span>Legacy secure host</span></div>
      </div>

      <h2>2006</h2>
      <ul>
        <li>ASAMS Annual Meeting 2006 — Minutes</li>
        <li>ASAMS BOG Meeting 2006 — Minutes</li>
        <li>ASAMS Secretary and Membership Summary 2006</li>
        <li>Treasury Report 2006</li>
        <li>Membership Summary 2006</li>
        <li>ASAMS Report to Council 2006</li>
      </ul>
      <p>Direct PDF URLs for 2006 were not exposed as crawlable hrefs on the legacy archive page.</p>

      <h2>Newsletters</h2>
      <ul>
        <li>2014 Winter Newsletter — linked on legacy site, currently <strong>404</strong></li>
        <li>1998 Winter Newsletter — linked on legacy site, currently <strong>404</strong></li>
      </ul>

      <p>Recent minutes are on the <a href="minutes.html">Minutes</a> page.</p>""",
        footer_right='<a href="minutes.html">Minutes</a> · <a href="index.html">Home</a>',
    ),
)

write(
    "public/moc.html",
    page(
        "MOC / Continuing Certification — ASAMS",
        "moc.html",
        "Certification",
        "Continuing Certification",
        "Resources for diplomates maintaining certification in Aerospace Medicine.",
        """      <h2>ABPM Continuing Certification Program</h2>
      <p>
        The American Board of Preventive Medicine’s Continuing Certification Program (CCP) provides an avenue for diplomates
        to demonstrate commitment to lifelong learning and to fulfill ABPM’s obligation to the public to ensure diplomates
        maintain their knowledge and skills and improve the practice of their specialty or subspecialty.
      </p>
      <p>
        ABPM created its CCP in response to diplomate feedback calling for a simpler, more meaningful program and an alternative
        to the traditional high-stakes Maintenance of Certification exam. ABPM’s CCP complies with the American Board of Medical
        Specialties’ Standards for Continuing Certification.
      </p>
      <p>
        ABPM diplomates who possess time-limited certificates must participate in ABPM’s CCP to remain certified.
        Maintenance of a primary board certification is not a requirement for continuing certification in an ABPM subspecialty.
      </p>
      <div class="doc-list">
        <div class="doc-item"><a href="https://physicianportal.theabpm.org/abpmssa/" target="_blank" rel="noopener">ABPM Physician Portal</a><span>Find your specific requirements</span></div>
      </div>

      <h2>Osteopathic continuous certification</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.aocopm.org/" target="_blank" rel="noopener">AOCOPM</a><span>American Osteopathic College of Occupational &amp; Preventive Medicine</span></div>
        <div class="doc-item"><a href="docs/AOBPM_LA_Registration_Email.pdf" target="_blank" rel="noopener">Osteopathic Continuous Certification details</a><span>PDF · mirrored locally</span></div>
      </div>""",
    ),
)

write(
    "public/about.html",
    page(
        "About — ASAMS",
        "about.html",
        "About",
        "The Society",
        "A non-profit voice for Aerospace Medicine specialists in the United States, and a constituent organization of the Aerospace Medical Association (AsMA).",
        """      <h2>Who we are</h2>
      <p>
        The Society is a non-profit organization created to serve as a voice for and represent the professional needs of
        Aerospace Medicine specialists in the United States. The Society is a constituent organization of the Aerospace
        Medical Association (AsMA). Members are specialists in the field of Aerospace Medicine dedicated to the advancement
        of aviation and space medicine.
      </p>

      <h2>Our logo</h2>
      <p>
        Our distinctive logo was designed and created by Dr. Joe Ortega and Dr. Bill Sneeder. The logo represents our far
        reaching medical specialty with five elements: the Wright flyer that represent our aviation roots and where we have
        been; a futuristic air/space vehicle with a prominent contrail representing the advancement of flight; a background of
        stars and the Earth that represents commitment to aviation and space activities; and lastly a stylized wooden propeller
        to substitute for the traditional wand of Hermes in the caduceus that reflects our medical profession.
      </p>
      <p>
        The motto for the Society is <em>Infrenatus terrarum</em> or “unbound to Earth”, which further represents that our
        practice is not a traditional clinical practice.
      </p>

      <h2>Our unique medical specialty</h2>
      <p>
        Aerospace Medicine is a unique and challenging specialty within Preventive Medicine. However, it also is a
        multidisciplinary specialty that draws from various other clinical specialties such as environmental medicine,
        internal medicine, neurology, ophthalmology, otorhinolaryngology, pathology, and psychiatry to provide comprehensive
        medical services to aerospace personnel and their families. Additionally, Aerospace Medicine practitioners do not
        limit their practice solely to clinical medicine. A significant part of the practice is to enhance safety within the
        aerospace environment and industry. To accomplish this, practitioners must have a working knowledge of diverse
        non-clinical disciplines such as human factors, physiology, psychology, toxicology, aerospace engineering, and aeronautics.
      </p>
      <p>
        Several civilian and military residency programs exist to train physicians in this specialty. Typically, postgraduate
        training following internship will last from two to three years. This includes one year for a required Master in Public
        Health (MPH) or Master of Science (MS) degree, plus one or two years of clinical and practical training. Specialists in
        Aerospace Medicine in the United States are certified by either the American Board of Preventive Medicine or the American
        Osteopathic Board of Preventive Medicine. It is not unusual for Aerospace Medicine specialists to be Board-certified in
        other clinical or surgical specialties.
      </p>
      <p>
        Upon completion of training specialists in Aerospace Medicine may practice in a variety of different settings such as
        airlines, aircraft manufacturers, civilian Federal government agencies, military services, or universities. Clinical
        practice may vary from a traditional primary care setting to very unique occupational medicine in harsh environments with
        environmental hazards such as noise, heat, cold, low pressure, toxic chemicals, radiation, and vibration. Specific
        activities may include aircraft accident investigation, aeromedical certification, clinical care, consultation work, life
        systems design, occupational health, regulatory activities, and space medicine. As a subspecialty of Preventive Medicine,
        the primary focus of Aerospace Medicine is the enhancement and promotion of health and safety of those involved in
        aerospace activities.
      </p>

      <h2>The Society is dedicated to</h2>
      <ul>
        <li>Establishing standards for the specialty of Aerospace Medicine, including but not limited to, the development of core-competencies for residents in Aerospace Medicine and practice guidelines for Aerospace Medicine practitioners.</li>
        <li>Representing and promoting the interests of physicians who specialize in Aerospace Medicine.</li>
        <li>Promoting and preserving the highest professional standards of care among practitioners of Aerospace Medicine.</li>
        <li>Interesting young physicians and medical students in the specialty of Aerospace Medicine.</li>
        <li>Increasing the value of the specialty of Aerospace Medicine to prospective employers.</li>
      </ul>

      <h2>Our beginnings</h2>
      <p>
        ASAMS was first envisioned in June 1997, as The American College of Aerospace Medicine. On May 17, 1998, the College
        petitioned the Executive Council of the Aerospace Medical Association (AsMA) for constituent status in that organization.
        After considerable debate, both within AsMA and the College, and to meet requirements set by AsMA, a name change was
        proposed and later ratified by the membership. In May 1998, the College became The American Society of Aerospace Medicine
        Specialists or ASAMS. Eighty-five founding members and other interested physicians attended the first organizational
        meeting in Seattle, Washington on Thursday, May 21, 1998. The Society has met annually since then at AsMA’s annual
        scientific meeting.
      </p>

      <h2>Aerospace Medicine core competencies</h2>
      <div class="doc-list">
        <div class="doc-item"><a href="https://www.potomacinstitute.org/index.php/reports/aerospace-medicine-core-competencies" target="_blank" rel="noopener">Potomac Institute for Policy Studies — Aerospace Medicine Core Competencies Final Report</a><span>External report</span></div>
      </div>""",
        footer_right='<a href="index.html">Home</a> · <a href="membership.html">Membership</a>',
    ),
)

# Patch home page local PDF links
index = (ROOT / "public/index.html").read_text(encoding="utf-8")
index = index.replace(
    "https://www.asams.org/index_htm_files/ASAMS_Past_Presidents_2026Jul.pdf",
    "docs/ASAMS_Past_Presidents_2026Jul.pdf",
)
index = index.replace(
    "https://www.asams.org/index_htm_files/Past_Meetings_2026Jul.pdf",
    "docs/Past_Meetings_2026Jul.pdf",
)
# Ensure Guidelines nav exists
if 'href="practice-guidelines.html"' not in index:
    index = index.replace(
        '<a href="ethics.html">Ethics</a>',
        '<a href="ethics.html">Ethics</a>\n        <a href="practice-guidelines.html">Guidelines</a>',
    )
write("public/index.html", index)

write(
    "public/practice-guidelines.html",
    page(
        "Practice Guidelines — ASAMS",
        "practice-guidelines.html",
        "Standards",
        "Practice Guidelines",
        "ASAMS develops and disseminates practice guidelines for Aerospace Medicine practitioners as part of its constitutional objectives.",
        """      <div class="note">
        <strong>Content gap on the legacy site.</strong>
        The live Practice Guidelines page exposed almost no extractable text or PDF links during migration.
        Confirm guideline PDFs with Robert’s local Xara/export files, then place them in <code>public/docs/</code>.
      </div>
      <p>
        Until local guideline PDFs are available, the Standards and Competencies committee chair is the contact for current materials.
        Related ethics documents are already mirrored on the <a href="ethics.html">Ethics</a> page.
      </p>
      <div class="cta-row">
        <a class="btn btn-secondary" href="officers.html">View committee chairs</a>
        <a class="btn btn-secondary" href="about.html">About ASAMS standards work</a>
      </div>""",
    ),
)

readme = """# ASAMS website

Modern static rebuild of [asams.org](https://www.asams.org/) for the American Society of Aerospace Medicine Specialists.

Phase 1 informational site — content migrated from the live Xara site, redesigned for GitHub + Cloudflare Pages.

## Local preview

```powershell
cd public
python -m http.server 8080
```

Visit `http://localhost:8080`.

## Cloudflare Pages

| Setting | Value |
| --- | --- |
| Production branch | `main` |
| Framework preset | None |
| Build command | *(leave blank)* |
| Build output directory | `public` |

## Documents

Mirrored locally under `public/docs/` (ethics panels/guidelines, past presidents, historical meetings, AOCOPM OCC PDF).

`asams.org/secure/` minutes and archive PDFs require Basic Auth (HTTP 401) and still link to the legacy host until Robert supplies local copies. See `public/docs/README.md`.

## Site map

Home, About, Officers, Berry Award, Membership, Minutes, Ethics, Guidelines, MOC, Constitution, Bylaws, Archive.
"""
write("README.md", readme)

print("done")
