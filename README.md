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

Phase 1 is the public informational site. **Phase 2** adds member login (EmDash Subscribers) and a gated member portal.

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

## Cloudflare auth

This project uses **Wrangler** for build/deploy (`wrangler.jsonc`). Optional **`cf`** CLI covers broader Cloudflare API tasks and keeps a separate login.

### Wrangler (required for deploy)

```powershell
npx wrangler login
npx wrangler whoami
```

Complete the browser OAuth prompt. Credentials are stored locally under the Wrangler config directory (not in the repo).

**Status (2026-11-29):** Wrangler OAuth completed successfully for this machine (`npx wrangler login` → “Successfully logged in.”).

### Optional: `cf` CLI

```powershell
npm install -g cf
cf auth login
cf auth whoami
```

`cf` does **not** reuse the Wrangler session. Approve the device code at https://dash.cloudflare.com/oauth2/device/verify when prompted.

## Deploy (Cloudflare)

```powershell
npx wrangler login   # once per machine / when token expires
npm run deploy
```

**Live Worker:** https://asams.aprashar.workers.dev  

`wrangler.jsonc` binds D1 `asams`, R2 `asams-media`, and KV `SESSION` (`asams-session`). After first deploy, set the EmDash encryption secret (from local `.env`, never commit it):

```powershell
npx wrangler secret put EMDASH_ENCRYPTION_KEY
```

Admin setup: https://asams.aprashar.workers.dev/_emdash/admin

### EmDash D1 migrations

After a production build writes `.emdash/migrations.json`, apply core migrations to the remote D1 database **before** relying on admin/setup. `emdash migrate` needs `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` in the shell (it does not load `.env`).

```powershell
$env:CLOUDFLARE_ACCOUNT_ID = "ae7303f9e9bf5596918d9b8e98e06a0f"
# Prefer a scoped API token with D1 Edit. Wrangler OAuth can work for interactive ops.
npx emdash migrate --status --wrangler-config wrangler.jsonc
npx emdash migrate --wrangler-config wrangler.jsonc
npx emdash migrate --check --wrangler-config wrangler.jsonc
```

Non-interactive apply also needs `--expected-target-fingerprint` from `--status`. If a stale lock blocks apply, use `--take-over-lock <id>` from `--status` after confirming no other migrator is running.

## Site map

| Route | Source |
| --- | --- |
| `/` | Homepage |
| `/about`, `/officers`, `/berry-award` | Society |
| `/membership`, `/moc` | Members |
| `/minutes`, `/ethics`, `/practice-guidelines`, `/archive` | Resources |
| `/constitution`, `/bylaws` | Governance |
| `/posts`, `/posts/:slug` | CMS updates |
| `/members`, `/members/login`, `/members/documents` | Member portal (signed-in Subscribers+) |
| `/category/:slug`, `/tag/:slug` | Update taxonomies |
| `/:slug` | Additional CMS pages |

### Member access (Phase 2)

1. In EmDash admin → **Users**, invite the member and choose role **Subscriber** (or higher).
2. They open **Members → Member login** (or `/members/login`), complete the passkey / invite flow.
3. After sign-in, open **Member portal** (`/members`) for documents and tools.
4. Sign out from the portal (POST `/api/members/logout`).

Editors already signed into admin are already members for portal gates (role ≥ Subscriber).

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
