# Document mirror status

## Mirrored locally (`public/docs`)

- ASAMS_Past_Presidents_2026Jul.pdf
- Past_Meetings_2026Jul.pdf
- ASAM_Ethics_Guidelines_2026b.pdf / 2012
- ASAM_Expert_Witness_Position_2026b.pdf / 2012
- Aeromedical_Ethics_Panel_2023–2026.pdf
- AOBPM_LA_Registration_Email.pdf

## Not mirrored — HTTP Basic Auth on asams.org/secure/

Minutes, BOG reports, and archive PDFs under `/secure/` return 401 Unauthorized.
They still link to the legacy host until local copies are provided.

## Broken on source site

- Newsletter 1998 / 2014 Winter PDFs return 404 on the live site.

## Serving

In the Astro + EmDash app these files are static assets at `/docs/...`.
