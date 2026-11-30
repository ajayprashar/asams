# ASAMS — agent notes

This is an EmDash site on Astro (Cloudflare). Public institutional pages are Astro routes with ASAMS design; updates and optional CMS pages use EmDash collections.

## Commands

```bash
npm run dev              # Astro + EmDash local server
npm run build            # Production build
npm run deploy           # Build + wrangler deploy
npx emdash types         # Regenerate types from a running site
npx wrangler login       # Cloudflare OAuth for Wrangler (once per machine)
npx wrangler whoami      # Confirm Wrangler auth
```

Admin UI: `http://localhost:4321/_emdash/admin`

Wrangler login was completed on this machine on 2026-11-29. `cf auth login` is separate and optional.

## Key files

| File | Purpose |
| --- | --- |
| `astro.config.mjs` | Astro + EmDash + D1/R2; `authProviders: []`; Resend plugin |
| `wrangler.jsonc` | Worker name, D1, R2, KV, Durable Objects |
| `seed/seed.json` | Collections, taxonomies, menus, starter update |
| `src/layouts/Base.astro` | ASAMS chrome + EmDash head/body hooks |
| `src/styles/global.css` | Design system |
| `src/content/pages/*.html` | Institutional page bodies |
| `src/pages/*.astro` | Public routes |
| `docs/ARCHITECTURE.md` | Live config, bindings, secrets, production cutover |
| `docs/AUTH.md` | Invite-only + Resend runbook |

## Auth (active)

- Invite-only; **no OAuth**. Magic link via Resend; From `noreply@talleyroad.org` (domain verified 2026-11-30).
- Deploy with `$env:RESEND_API_KEY` set so `emdash-resend` is bundled; also `wrangler secret put RESEND_API_KEY`.
- Admin email: `ajay@aprashar.com`. Members: invite as **Subscriber+**; gate `/members/*` with `isMember()`.

## Rules

- Keep institutional look: Manrope, paper `#f7f5f0`, monochrome rules, no purple/glow defaults.
- Prefer editing `src/content/pages/*.html` + matching `src/pages/<slug>.astro` for core society pages.
- Use EmDash `posts` for announcements/updates.
- All CMS content routes stay server-rendered (`output: "server"`).
- Image fields are objects; render with `<Image image={...} />` from `emdash/ui`.
- Do not commit `.env` or Wrangler secrets.
- This project has `wrangler.jsonc`, so use Wrangler for `dev` / `build` / `deploy`. Prefer `cf` for Cloudflare API/resource tasks (DNS, zones, account) unless migrating to `cloudflare.config.ts`.
- Do not re-add Google/OAuth unless explicitly requested; keep invite-only + Resend.

## Skills

Template skills live under `.agents/skills/` (building-emdash-site, creating-plugins, emdash-cli).

## Docs MCP

EmDash docs MCP: `https://docs.emdashcms.com/mcp` (configured in `.mcp.json` / `.cursor/mcp.json`).
