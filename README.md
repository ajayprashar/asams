# ASAMS website

American Society of Aerospace Medicine Specialists — public site and CMS foundation for [asams.org](https://www.asams.org/).

Built with **Astro + EmDash** on **Cloudflare Workers** (D1 database, R2 media).

## Architecture

| Layer | Role |
| --- | --- |
| Astro pages (`src/pages`) | Public routes, institutional content, updates |
| EmDash CMS (`/_emdash/admin`) | Editable updates/pages, media, menus, schema |
| Cloudflare Workers | Runtime |
| D1 | CMS database |
| R2 | Media storage |

Phase 1 keeps the public informational site. Phase 2 can add membership features on the same stack.

## Design

Monochrome, document-first editorial style (influenced by [kovalseo.com](https://kovalseo.com/)), adapted for institutional ASAMS content: Manrope, paper background, strong rules, grayscale meeting photography.

## Local development

```powershell
npm install
npm run dev
```

- Site: http://localhost:4321
- Admin: http://localhost:4321/_emdash/admin

On first admin visit, EmDash runs migrations and applies `seed/seed.json`.

Copy `.env.example` to `.env` if you need a fresh encryption key (a key is already created locally during scaffolding).

## Deploy (Cloudflare)

```powershell
npx wrangler login
npm run deploy
```

`wrangler.jsonc` provisions the `asams` D1 database and `asams-media` R2 bucket on first deploy.

## Site map

| Route | Source |
| --- | --- |
| `/` | Homepage |
| `/about`, `/officers`, `/berry-award` | Society |
| `/membership`, `/moc` | Members |
| `/minutes`, `/ethics`, `/practice-guidelines`, `/archive` | Resources |
| `/constitution`, `/bylaws` | Governance |
| `/posts`, `/posts/:slug` | CMS updates |
| `/category/:slug`, `/tag/:slug` | Update taxonomies |
| `/:slug` | Additional CMS pages |

## Documents

Mirrored under `public/docs/` (ethics panels/guidelines, past presidents, historical meetings, AOCOPM OCC PDF).

`asams.org/secure/` minutes and archive PDFs require Basic Auth (HTTP 401) and still link to the legacy host until local copies are supplied. See `public/docs/README.md`.

## Backup / rollback

Before this migration:

- Branch: `backup/static-html-2026-11-29`
- Tag: `static-pre-emdash-2026-11-29`

Restore the previous static site with:

```powershell
git checkout static-pre-emdash-2026-11-29
```

## Project layout

```
src/
  components/     Header, footer
  content/pages/  HTML partials for institutional pages
  layouts/        Base.astro (EmDash + ASAMS chrome)
  pages/          Astro routes
  styles/         global.css (design system)
  worker.ts       Cloudflare Worker entry
public/           Static assets + docs PDFs
seed/seed.json    EmDash schema + starter update
```

## Agent notes

See `AGENTS.md` for EmDash-specific commands and conventions.
See `MIGRATION.md` for the static → EmDash switch details.
