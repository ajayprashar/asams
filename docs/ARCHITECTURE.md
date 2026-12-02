# ASAMS architecture (active configuration)

Reproduce this stack for a new environment (staging Worker today → custom-domain production later).

**Canonical public origin (2026-12-02):** https://dev.talleyroad.org  
**Worker default hostname:** https://asams.aprashar.workers.dev (same Worker)  
**EmDash admin:** https://dev.talleyroad.org/_emdash/admin  
**Member portal:** https://dev.talleyroad.org/members  
**Mail From:** `ASAMS <noreply@talleyroad.org>` (Resend domain verified)  
**`EMDASH_SITE_URL` secret + build env:** `https://dev.talleyroad.org`  

## Diagrams

### Runtime topology

```mermaid
flowchart TB
  subgraph clients [Clients]
    Browser[Browser]
  end

  subgraph cf [Cloudflare]
    Worker["Worker: asams"]
    D1["D1: asams"]
    R2["R2: asams-media"]
    KV["KV: asams-session"]
    DO["DO: EmDashRoom"]
  end

  subgraph email [Email]
    Resend[Resend API]
  end

  Browser -->|"HTTPS *.workers.dev"| Worker
  Worker --> D1
  Worker --> R2
  Worker --> KV
  Worker --> DO
  Worker -->|"emdash-resend magic links / invites"| Resend
  Resend -->|"email to ajay@aprashar.com or invitees"| Browser
```

### Invite-only auth (no OAuth)

```mermaid
flowchart LR
  Admin[Admin in EmDash] -->|"Users → invite Subscriber+"| Invite[Invite link or email]
  Invite --> User[Invitee]
  User --> Choice{Finish signup}
  Choice -->|Magic link| Resend[Resend]
  Choice -->|Passkey| Passkey[Device passkey]
  Resend --> Session[EmDash session]
  Passkey --> Session
  Session --> Portal["/members gated by isMember"]
  Session --> CMS["/_emdash/admin if role allows"]
```

### Request paths

```mermaid
flowchart TB
  Req[Incoming request] --> Worker[asams Worker]
  Worker --> Public["Public Astro pages\n/about, /posts, …"]
  Worker --> Members["/members/*\nrequires Subscriber+"]
  Worker --> Admin["/_emdash/*\nCMS + login"]
  Members --> Auth{EmDash session?}
  Auth -->|no| Login["/_emdash/admin/login"]
  Auth -->|yes| Portal[Member portal]
  Admin --> Email[Settings → Email\nemdash-resend]
```

## Stack

| Layer | Choice | Notes |
| --- | --- | --- |
| Framework | Astro 7 (`output: "server"`) | All CMS/public content routes are SSR |
| CMS | EmDash 1.6 | Admin at `/_emdash/admin` |
| Runtime | Cloudflare Workers | Entry: `src/worker.ts` |
| Deploy tool | Wrangler (`wrangler.jsonc`) | `npm run deploy` = `astro build && wrangler deploy` |
| Database | D1 `asams` | Binding `DB` |
| Media | R2 `asams-media` | Binding `MEDIA` |
| Sessions | KV `asams-session` | Binding `SESSION` |
| Co-editing | Durable Object `EmDashRoom` | Binding `EMDASH_ROOMS` |
| Email | Resend via `emdash-resend` | Magic links + invites (no OAuth) |
| Auth model | Invite-only | `authProviders: []` — passkey or email magic link |

## Cloudflare account & bindings

| Item | Value |
| --- | --- |
| Account ID | `ae7303f9e9bf5596918d9b8e98e06a0f` |
| Worker name | `asams` |
| D1 database name | `asams` |
| D1 database ID | `3c2968e7-f8f7-4e90-8d04-0ea15240bcdd` |
| R2 bucket | `asams-media` |
| KV namespace | `asams-session` |
| KV namespace ID | `7f925be171744ef687f328faccd0fddf` |
| Cron | `* * * * *` (EmDash maintenance) |
| Compatibility date | `2026-02-24` + `nodejs_compat` |

Defined in `wrangler.jsonc`. Do not recreate IDs casually — point a new Worker at new resources, or reuse these for the same site.

## Application layout

```
astro.config.mjs     EmDash + D1/R2 + empty authProviders + conditional Resend plugin
wrangler.jsonc       Worker name + bindings
src/worker.ts        Cloudflare Worker entry
src/pages/           Public Astro routes (institutional + /members/*)
src/content/pages/   HTML bodies for society pages
src/layouts/Base.astro
src/utils/auth.ts    isMember() / session helpers (Subscriber+)
seed/seed.json       Collections, menus, starter content
docs/AUTH.md         Auth runbook (invite-only + Resend)
```

Public institutional pages are Astro + design system. Announcements use EmDash `posts`. Member gates use `Astro.locals.user` (EmDash session); `/members/*` requires role ≥ Subscriber.

## Auth & email (summary)

Full runbook: [`AUTH.md`](./AUTH.md).

| Setting | Active value |
| --- | --- |
| OAuth providers | **None** (`authProviders: []`) |
| Signup policy | Invite-only (no `allowed_domains` unless you add them in admin) |
| Admin user email | `ajay@aprashar.com` |
| Sign-in methods | Email magic link (Resend) or passkey |
| Resend plugin | `emdash-resend` (must be enabled under **Plugins**) |
| Email provider in admin | **Settings → Email** → `emdash-resend` |
| Sending domain | **`talleyroad.org`** (verified in Resend 2026-11-30 via Cloudflare Auto configure) |
| From address | `noreply@talleyroad.org` |
| From display name | `ASAMS` |
| Reply-To | `ajay@aprashar.com` |
| DNS (Cloudflare, DNS only) | CNAME `send` → `send.forge.rmta.net`; CNAME `rsend` → `rsend.forge.rmta.net`; TXT `resend._domainkey` (DKIM) |

**Do not use Google/GitHub/Microsoft OAuth** for this deployment unless you deliberately re-add a provider and secrets. Full Resend domain steps: [`AUTH.md`](./AUTH.md).

## Worker secrets (required)

Set with `npx wrangler secret put <NAME>` (never commit values):

| Secret | Purpose |
| --- | --- |
| `EMDASH_ENCRYPTION_KEY` | EmDash crypto (same idea as local `.env`) |
| `EMDASH_SITE_URL` | Public origin: `https://dev.talleyroad.org` |
| `RESEND_API_KEY` | Resend API key (`re_…`) |

Optional build-time env (not secrets, but used by `astro.config.mjs`):

| Env | Default if unset |
| --- | --- |
| `RESEND_FROM_EMAIL` | `noreply@talleyroad.org` |
| `RESEND_FROM_NAME` | `ASAMS` |
| `RESEND_REPLY_TO` | `ajay@aprashar.com` |

### Critical: Resend at **build** time

`emdash-resend` is only registered when `process.env.RESEND_API_KEY` is set during `astro build`. The key is passed into the plugin config and shipped in the Worker bundle.

Every deploy that should keep email working:

```powershell
npx wrangler secret put RESEND_API_KEY   # once / when rotating
$env:RESEND_API_KEY = "re_..."           # same key for this build
$env:EMDASH_SITE_URL = "https://dev.talleyroad.org"
npm run deploy
```

Worker secret alone is **not** enough if the build ran without `RESEND_API_KEY` in the shell.

Rotate Resend keys after accidental exposure (terminal history, chat, committed `dist/`). After rotate: update Worker secret **and** redeploy with the new key in the build env.

## Reproduce on a new Cloudflare environment

1. **Cloudflare resources**
   - Create D1, R2, KV (or reuse IDs above).
   - Update `wrangler.jsonc` bindings.
   - Enable R2 on the account if needed.

2. **Secrets**
   - `EMDASH_ENCRYPTION_KEY`, `EMDASH_SITE_URL`, `RESEND_API_KEY`.

3. **Build & deploy**
   - Shell must include `RESEND_API_KEY` (see above).
   - `npm run deploy`.

4. **D1 migrations**
   - After build produces `.emdash/migrations.json`:
   ```powershell
   $env:CLOUDFLARE_ACCOUNT_ID = "ae7303f9e9bf5596918d9b8e98e06a0f"
   # + CLOUDFLARE_API_TOKEN with D1 edit
   npx emdash migrate --wrangler-config wrangler.jsonc
   ```

5. **First admin**
   - Open `/_emdash/admin` on first boot (setup wizard), **or** ensure an admin row exists with the email that will receive magic links.
   - Current production admin: `ajay@aprashar.com`.

6. **Activate email in EmDash UI**
   - **Plugins** → enable `emdash-resend`.
   - **Settings → Email** → provider `emdash-resend` → Save → **Send Test**.
   - Confirmed: From `ASAMS <noreply@talleyroad.org>` after domain verify.

7. **Members**
   - **Users** → invite as **Subscriber** (or higher).
   - Invitee uses magic link or passkey.
   - Portal: `/members` (gated by `isMember()`).

## Production cutover (custom domain, e.g. asams.org)

When leaving `*.workers.dev` / demo domain:

1. Attach custom domain to Worker `asams` in Cloudflare (same pattern as `dev.talleyroad.org`).
2. Set `EMDASH_SITE_URL` (secret + build env) to the public HTTPS origin.
3. Sending mail already works via verified **`talleyroad.org`**. For a society From address on another domain, verify that domain in Resend the same way (Auto configure on Cloudflare), then set `RESEND_FROM_EMAIL` and redeploy.
4. Redeploy with `RESEND_API_KEY` in the shell.
5. Smoke-test: admin magic link, invite to a non-admin mailbox, `/members`.

## What not to reintroduce

- Google / GitHub / Microsoft OAuth secrets or `authProviders` entries (removed by design).
- `beth.t@example.com` or long-term `onboarding@resend.dev` as From once a real domain is verified.
- Deploying without `RESEND_API_KEY` in the build environment (silently drops the email plugin).
- Cloudflare **Proxied** (orange cloud) on Resend CNAMEs — keep **DNS only**.

## Theme backup (aerospace atmosphere, 2026-12-01)

Small visual/copy pass: cooler altitude paper, horizon rule, hero sky wash, specialty definition on the home lead.  
Rollback point: git branch `backup/theme-pre-aerospace-2026-12-01` (same commit as pre-change `main`).

```powershell
git checkout backup/theme-pre-aerospace-2026-12-01 -- src/styles/global.css src/content/pages/home.html
```

## Related docs

- [`AUTH.md`](./AUTH.md) — day-to-day auth / invite / Resend runbook  
- [`../README.md`](../README.md) — overview, deploy, site map  
- [`../AGENTS.md`](../AGENTS.md) — agent conventions  
- [`../MIGRATION.md`](../MIGRATION.md) — static → EmDash migration history  
