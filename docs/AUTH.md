# ASAMS authentication (invite-only + Resend)

**Status (2026-12-02):** Canonical public origin is https://dev.talleyroad.org (also on https://asams.aprashar.workers.dev).  
Architecture + resource IDs: [`ARCHITECTURE.md`](./ARCHITECTURE.md).

## Model

| Item | Value |
| --- | --- |
| OAuth | **Disabled** — `authProviders: []` in `astro.config.mjs` |
| Account creation | **Invite-only** (or matching existing user email) |
| Admin email | `ajay@aprashar.com` |
| Sign-in | **Email magic link** (Resend) or **passkey** |
| Members | EmDash role ≥ **Subscriber**; portal at `/members` |
| Sending domain | **`talleyroad.org`** (verified in Resend via Cloudflare DNS) |
| From | `ASAMS <noreply@talleyroad.org>` |
| Reply-To | `ajay@aprashar.com` |

No Google / GitHub / Microsoft. Opening `/_emdash/admin/login` without an invite cannot create a new account.

## End-user flows

### Admin / officer login

1. https://dev.talleyroad.org/_emdash/admin/login  
2. **Sign in with email link** → enter `ajay@aprashar.com`  
3. Open the link from the inbox (From: `ASAMS <noreply@talleyroad.org>`)

Passkeys work if registered under **Settings → Security**.

### Invite a member

1. Admin → **Users** → invite (role **Subscriber** for portal access; use Admin only when intended).  
2. EmDash emails the invite via Resend to any address (domain verified).  
3. Invitee finishes with magic link or passkey.  
4. They open https://dev.talleyroad.org/members  

### Member portal

- Nav: **Members → Member login** → EmDash login → `/members`  
- Gated by `src/utils/auth.ts` (`isMember()`).

## Resend setup (what we did)

### Account + API key

1. Signed up at [resend.com](https://resend.com/) with **`ajay@aprashar.com`**.  
2. Created API key (`re_…`) — **send-only** keys cannot manage domains via API.  
3. `npx wrangler secret put RESEND_API_KEY` (secret **name** must be `RESEND_API_KEY`, not the key string).

### Verified sending domain `talleyroad.org` (2026-11-30)

Before domain verify, Resend testing mode could only email `ajay@aprashar.com`. Invites to other addresses (e.g. Live.com) failed with “Failed to create invite.”

Steps completed:

1. Resend → **Domains** → **Add Domain** → `talleyroad.org` (region us-east-1; return-path `send`; tracking subdomain `links`; tracking off).  
2. Chose **Auto configure** → Cloudflare → **Authorize** DNS records for `talleyroad.org`.  
3. Records added (DNS only, not proxied):

| Type | Name | Content |
| --- | --- | --- |
| CNAME | `send` | `send.forge.rmta.net` |
| CNAME | `rsend` | `rsend.forge.rmta.net` |
| TXT | `resend._domainkey` | DKIM public key (`p=MIGf…`) |

4. Optional recommended: TXT `_dmarc` = `v=DMARC1; p=none;` (add later if desired).  
5. Resend status → **Verified**.  
6. App From default set to `noreply@talleyroad.org` and redeployed with `RESEND_API_KEY` in the build env.

### Worker secret + deploy

`RESEND_API_KEY` must exist as a Worker secret **and** in the shell during `astro build`.

```powershell
npx wrangler secret put RESEND_API_KEY
# paste re_... when prompted

$env:RESEND_API_KEY = "re_..."   # same key — required for this deploy
# optional override:
# $env:RESEND_FROM_EMAIL = "noreply@talleyroad.org"
npm run deploy
```

Also keep:

```powershell
npx wrangler secret put EMDASH_ENCRYPTION_KEY
npx wrangler secret put EMDASH_SITE_URL
# value: https://dev.talleyroad.org
```

Every email-capable deploy must also set the site URL in the **build** shell (same as the secret):

```powershell
$env:EMDASH_SITE_URL = "https://dev.talleyroad.org"
$env:RESEND_API_KEY = "re_..."
npm run deploy
```

### EmDash UI (one-time per environment)

1. **Plugins** → enable **emdash-resend**.  
2. **Settings → Email** → provider **emdash-resend** → **Save Settings**.  
3. **Send Test** (any recipient now that the domain is verified).  
4. Expect From: `ASAMS <noreply@talleyroad.org>`.

## Config reference (`astro.config.mjs`)

```js
authProviders: [],
plugins: [
  // only if process.env.RESEND_API_KEY is set at build:
  resendEmail({
    apiKey: process.env.RESEND_API_KEY,
    from: {
      email: process.env.RESEND_FROM_EMAIL || "noreply@talleyroad.org",
      name: process.env.RESEND_FROM_NAME || "ASAMS",
    },
    replyTo: process.env.RESEND_REPLY_TO || "ajay@aprashar.com",
  }),
],
```

Local template: `.env.example`.

## Production (e.g. asams.org)

Same pattern: verify the production domain in Resend (Cloudflare Auto configure or manual DNS), set `RESEND_FROM_EMAIL` / `EMDASH_SITE_URL`, redeploy with `RESEND_API_KEY` in the shell.

## Lockout recovery

1. Fix Resend / From / rebuild with key in env.  
2. Or use a registered passkey.  
3. Or adjust admin `users.email` in remote D1 if needed:

```powershell
npx wrangler d1 execute asams --remote --command "SELECT id, email, role FROM users;"
```

## Pitfalls already hit

| Symptom | Cause | Fix |
| --- | --- | --- |
| `invalid_client` (Google) | Wrong Client ID | N/A — Google removed |
| Self-signup not allowed | New email ≠ existing user, no invite | Invite or match admin email |
| Email not configured | No Resend in build / not selected | Build with `RESEND_API_KEY`; Plugins + Settings → Email |
| Test email 403 | From `beth.t@example.com` | Was `onboarding@resend.dev`; now use `@talleyroad.org` |
| Invite to non-account email failed | Resend testing mode | Verify `talleyroad.org` (done) |
| `wrangler secret put re_…` | Used key as **secret name** | `secret put RESEND_API_KEY`, value = key |
