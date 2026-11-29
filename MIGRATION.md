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
