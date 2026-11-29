# Migration: static HTML → Astro + EmDash

Date: 2026-11-29

## Why

- Keep a clean public site with the current ASAMS look
- Add a real CMS (EmDash) for updates and future membership work
- Deploy on Cloudflare Workers with D1 + R2

## Safety

| Artifact | Purpose |
| --- | --- |
| Branch `backup/static-html-2026-11-29` | Full pre-migration tree |
| Tag `static-pre-emdash-2026-11-29` | Named restore point |
| `C:\AI\_asams_migrate\static-public-backup` | Local filesystem copy of `public/` |

## What changed

**Removed**

- Flat `public/*.html` static site
- Old Python polish/nav helper scripts under `tools/`
- Cloudflare Pages “serve `public/` as-is” workflow

**Added**

- Astro + EmDash Cloudflare starter structure
- ASAMS layout, CSS, and institutional routes
- EmDash seed (`posts` as Updates, menus, taxonomies)
- Worker deploy config (`asams` D1, `asams-media` R2)

**Preserved**

- Design system (ported to `src/styles/global.css`)
- Page copy (ported to `src/content/pages/*.html`)
- Assets and mirrored PDFs under `public/assets` and `public/docs`
- Git history; rollback via tag/branch above

## Rollback

```powershell
git checkout static-pre-emdash-2026-11-29
```

Or checkout `backup/static-html-2026-11-29`.

## Cloudflare setup progress

| Step | Status | Notes |
| --- | --- | --- |
| Cloudflare agent skills + MCP | Done | Skills under `~/.agents/skills` and project `.agents/skills`; MCP in `.cursor/mcp.json` |
| `cf` CLI installed | Done | `cf` v0.15.0 (`npm install -g cf`) |
| Wrangler login | Done (2026-11-29) | `npx wrangler login` → Successfully logged in; verify with `npx wrangler whoami` |
| `cf auth login` | Pending | Separate from Wrangler; complete device OAuth if using `cf` |
| First `npm run deploy` | Succeeded (2026-11-29) | After enabling R2, created `asams-media`; bound existing KV `asams-session` (`SESSION`); D1 `asams` ID in `wrangler.jsonc` |
| Worker URL | Live | https://asams.aprashar.workers.dev |
| EmDash D1 migrations | Done (2026-11-29) | Applied pending `075`–`098` via `emdash migrate` (took over stale lock); `--check` should be clean |
| Phase 2 member portal | In progress | Nav Member login → EmDash auth; `/members` + `/members/documents` gated by session; legacy secure PDFs still linked until mirrored |
