# Physical photo evidence directory

This directory is reserved for original Jowiphon hardware photographs and evidence-derived image copies. It must not contain AI-generated or stock images.

## Original photo discovery result

**NOT FOUND** in the current `main` tree or the four inspected historical engineering/evidence branches as of the RE-03 audit. Recursive tree inspection found no image files in those refs. Git history path queries for `1000004584` and `1000004585` returned no commits.

| Evidence ID | Expected original filename | Survey description | Status |
|---|---|---|---|
| JOW-PHOTO-001 | `1000004584` | Connector-side board photograph; reported QSFP-style cages, RJ45 and coax connectors | NOT FOUND |
| JOW-PHOTO-002 | `1000004585` | AST2500 package-marking photograph | NOT FOUND |

The survey descriptions are inherited reports, not independently inspected visual evidence in this audit. Do not substitute an HP printer photograph, stock server image, screenshot, or generated concept.

When originals are supplied, place unmodified files in `evidence/raw/photos/`, calculate SHA-256, update `evidence/photo-register.csv` and `evidence/manifest.json`, and inspect the actual pixels before promoting any claim. Annotated copies belong in `evidence/derived/`, with a source evidence ID and no alteration of the original.
