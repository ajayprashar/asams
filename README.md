# ASAMS website

Modern static rebuild of [asams.org](https://www.asams.org/) for the American Society of Aerospace Medicine Specialists.

Phase 1 informational site — content migrated from the live Xara site, redesigned in a clean, professional layout suitable for GitHub + Cloudflare Pages.

## Local preview

Open `public/index.html` in a browser, or from this folder:

```powershell
cd public
python -m http.server 8080
```

Then visit `http://localhost:8080`.

## Cloudflare Pages (from Notion plan)

| Setting | Value |
| --- | --- |
| Production branch | `main` |
| Framework preset | None |
| Build command | *(leave blank)* |
| Build output directory | `public` |

Demo subdomain approach is documented in Notion: *GitHub and Cloudflare Pages Demo Setup*.

## Site map

- Home, About, Officers, Berry Award, Membership
- Minutes, Ethics, MOC, Practice Guidelines
- Constitution, Bylaws, Archive

## Notes

- Document PDFs still link to the current asams.org / asams.org/secure hosts until files are copied into this repo.
- Practice Guidelines content was sparse on the live site; confirm PDFs with Robert before cutover.
- Visual CMS / multi-editor workflow is Phase 1 follow-up after hosting is proven.
