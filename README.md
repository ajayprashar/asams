# ASAMS website

American Society of Aerospace Medicine Specialists — public site and CMS foundation for [asams.org](https://www.asams.org/).

Built with **Astro + EmDash** on **Cloudflare Workers** (D1 database, R2 media).

## Architecture

| Layer | Role |
| --- | --- |
| Astro pages (`src/pages`) | Public routes, institutional content, updates |
| EmDash CMS (`/_emdash/admin`) | Editable updates/pages, media, menus, schema |
| Cloudflare Workers | Runtime (`asams` Worker) |
| D1 `asams` | CMS database |
| R2 `asams-media` | Media storage |
| KV `asams-session` | Sessions |
| Resend (`emdash-resend`) | Invite + magic-link email (invite-only auth) |

**Phase 1:** public informational site. **Phase 2:** invite-only member login (Subscriber+) and `/members` portal — no OAuth.

Full binding IDs, secrets, and production cutover checklist: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).  
Auth runbook: [`docs/AUTH.md`](docs/AUTH.md).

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

# Required every deploy that must keep magic-link email working:
$env:RESEND_API_KEY = "re_..."   # same value as Worker secret
npm run deploy
```

**Canonical site:** https://dev.talleyroad.org  
**Worker hostname:** https://asams.aprashar.workers.dev  

`wrangler.jsonc` binds D1 `asams`, R2 `asams-media`, and KV `SESSION` (`asams-session`). Worker secrets (never commit):

```powershell
npx wrangler secret put EMDASH_ENCRYPTION_KEY
npx wrangler secret put EMDASH_SITE_URL          # https://dev.talleyroad.org
npx wrangler secret put RESEND_API_KEY
```

Deploy with both site URL and Resend in the build shell (secrets alone are not enough for email):

```powershell
$env:EMDASH_SITE_URL = "https://dev.talleyroad.org"
$env:RESEND_API_KEY = "re_..."
npm run deploy
```

Admin: https://dev.talleyroad.org/_emdash/admin  
See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for resource IDs and a full reproduce checklist.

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

Invite-only — no Google/OAuth. See [`docs/AUTH.md`](docs/AUTH.md) and [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

1. Deploy with `RESEND_API_KEY` in the shell (and as a Worker secret); From defaults to `noreply@talleyroad.org` (Resend domain verified).
2. Admin → **Plugins** → enable `emdash-resend` → **Settings → Email** → select it → Send Test.
3. **Users** → invite as **Subscriber** (or higher).
4. Invitee finishes with **email magic link** or a **passkey**.
5. **Members → Member login** → `/members`.

Admin email in use: `ajay@aprashar.com`. Editors already in admin already pass the portal gate (role ≥ Subscriber).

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

## Docs

| Doc | Contents |
| --- | --- |
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | Live bindings, secrets, auth/email config, reproduce + production cutover |
| [`docs/AUTH.md`](docs/AUTH.md) | Invite-only + Resend runbook and pitfalls |
| [`AGENTS.md`](AGENTS.md) | EmDash agent conventions |
| [`MIGRATION.md`](MIGRATION.md) | Static → EmDash switch history |
