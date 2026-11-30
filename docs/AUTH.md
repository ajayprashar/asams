# ASAMS authentication (invite-only + Resend)

**Status (2026-11-29):** Working on https://asams.aprashar.workers.dev  
Architecture + resource IDs: [`ARCHITECTURE.md`](./ARCHITECTURE.md).

## Model

| Item | Value |
| --- | --- |
| OAuth | **Disabled** — `authProviders: []` in `astro.config.mjs` |
| Account creation | **Invite-only** (or matching existing user email) |
| Admin email | `ajay@aprashar.com` |
| Sign-in | **Email magic link** (Resend) or **passkey** |
| Members | EmDash role ≥ **Subscriber**; portal at `/members` |

No Google / GitHub / Microsoft. Opening `/_emdash/admin/login` without an invite cannot create a new account.

## End-user flows

### Admin / officer login

1. https://asams.aprashar.workers.dev/_emdash/admin/login  
2. **Sign in with email link** → enter `ajay@aprashar.com`  
3. Open the link from the inbox (From: `ASAMS <onboarding@resend.dev>`)

Passkeys work if registered under **Settings → Security**.

### Invite a member

1. Admin → **Users** → invite (role **Subscriber** for portal access).  
2. EmDash emails the invite when Resend is active, **or** copy the invite link and send it yourself.  
3. Invitee finishes with magic link or passkey.  
4. They open https://asams.aprashar.workers.dev/members  

### Member portal

- Nav: **Members → Member login** → EmDash login → `/members`  
- Gated by `src/utils/auth.ts` (`isMember()`).

## Resend (required)

### Resend account

1. Sign up at [resend.com](https://resend.com/) with **`ajay@aprashar.com`** (GitHub login is fine if that is the primary email).  
2. **API Keys → Create** → copy `re_…`.  
3. Until a custom domain is verified in Resend:
   - **From** must be `onboarding@resend.dev` (not `beth.t@example.com` — that returns 403).  
   - You can only send to the Resend account email (`ajay@aprashar.com`).

### Worker secret + deploy

`RESEND_API_KEY` must exist as a Worker secret **and** in the shell during `astro build` (the plugin is registered only if the env var is present at build time; the key is embedded in the Worker bundle).

```powershell
npx wrangler secret put RESEND_API_KEY
# paste re_... when prompted

$env:RESEND_API_KEY = "re_..."   # same key — required for this deploy
$env:RESEND_FROM_EMAIL = "onboarding@resend.dev"   # optional; this is the default
npm run deploy
```

Also keep:

```powershell
npx wrangler secret put EMDASH_ENCRYPTION_KEY
npx wrangler secret put EMDASH_SITE_URL
# value: https://asams.aprashar.workers.dev
```

### EmDash UI (one-time per environment)

1. **Plugins** → enable **emdash-resend** (toggle on).  
2. **Settings → Email** → provider **emdash-resend** → **Save Settings**.  
3. **Send Test** to `ajay@aprashar.com`.  
4. Expect subject like “Test email from ASAMS” from `ASAMS <onboarding@resend.dev>`.

Confirmed working after switching From to `onboarding@resend.dev`.

## Config reference (`astro.config.mjs`)

```js
authProviders: [],
plugins: [
  // only if process.env.RESEND_API_KEY is set at build:
  resendEmail({
    apiKey: process.env.RESEND_API_KEY,
    from: {
      email: process.env.RESEND_FROM_EMAIL || "onboarding@resend.dev",
      name: process.env.RESEND_FROM_NAME || "ASAMS",
    },
    replyTo: process.env.RESEND_REPLY_TO || "ajay@aprashar.com",
  }),
],
```

Local template: `.env.example`.

## Production (custom domain)

1. Verify sending domain in Resend (DNS).  
2. Set `RESEND_FROM_EMAIL` to an address on that domain (e.g. `noreply@asams.org`).  
3. Set `EMDASH_SITE_URL` to the public HTTPS origin.  
4. Redeploy with `RESEND_API_KEY` in the shell.  
5. Retest magic link + invite to a non-account mailbox.

## Lockout recovery

If email breaks and you have no passkey:

1. Fix Resend (From address, API key, rebuild with key in env).  
2. Or temporarily restore an OAuth provider (not preferred).  
3. Or adjust the admin `users.email` in remote D1 to an address you can receive on, then fix email delivery.

```powershell
npx wrangler d1 execute asams --remote --command "SELECT id, email, role FROM users;"
```

## Pitfalls already hit

| Symptom | Cause | Fix |
| --- | --- | --- |
| `invalid_client` (Google) | Wrong Client ID pasted | N/A — Google removed |
| Self-signup not allowed | New email ≠ existing user, no invite | Invite or match admin email |
| Email not configured | No Resend plugin in build / not selected | Build with `RESEND_API_KEY`; Plugins + Settings → Email |
| Test email 403 / failed | From `beth.t@example.com` | Use `onboarding@resend.dev` |
| `wrangler secret put re_…` | Used key as **secret name** | `secret put RESEND_API_KEY`, value = key |
