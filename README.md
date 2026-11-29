# ASAMS website

Modern static rebuild of [asams.org](https://www.asams.org/) for the American Society of Aerospace Medicine Specialists.

Phase 1 informational site — content migrated from the live Xara site, redesigned for GitHub + Cloudflare Pages.

## Design note

The current visual direction was influenced by [kovalseo.com](https://kovalseo.com/), adapted into a more document-friendly and institutionally appropriate style for ASAMS.

## Local preview

```powershell
cd public
python -m http.server 8080
```

Visit `http://localhost:8080`.

## Cloudflare Pages

| Setting | Value |
| --- | --- |
| Production branch | `main` |
| Framework preset | None |
| Build command | *(leave blank)* |
| Build output directory | `public` |

## Documents

Mirrored locally under `public/docs/` (ethics panels/guidelines, past presidents, historical meetings, AOCOPM OCC PDF).

`asams.org/secure/` minutes and archive PDFs require Basic Auth (HTTP 401) and still link to the legacy host until Robert supplies local copies. See `public/docs/README.md`.

## Site map

Home, About, Officers, Berry Award, Membership, Minutes, Ethics, Guidelines, MOC, Constitution, Bylaws, Archive.
