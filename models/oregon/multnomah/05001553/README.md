---
nrhp_ref: '05001553'
nrhp_refs_all:
- '05001553'
name: Lombard Automobile Buildings
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 123-35 NW Broadway;134 NW 8th Ave.
gers_id: 8da34bd5-04bf-4528-94b0-e7b05680a085
status: held
publishable: false
held_reason: HELD footprint one parcel vs two interconnected buildings
lon: -122.6782019
lat: 45.5242459
eave_height_m: 13.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001553
quality:
  verdict: held
  held_reason: HELD footprint one parcel vs two interconnected buildings
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint one parcel vs two interconnected buildings
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — HELD footprint one parcel vs two interconnected buildings'
sculpt: sculpt.py
source_script: pipeline/manual/05001553.py
model_file: models/oregon/multnomah/models-by-gers/8da34bd5-04bf-4528-94b0-e7b05680a085.gltf
index: models/oregon/multnomah/index.yaml
---

# 05001553 — Lombard Automobile Buildings

123-35 NW Broadway;134 NW 8th Ave., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint one parcel vs two interconnected buildings. GERS `8da34bd5-04bf-4528-94b0-e7b05680a085`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001553.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint one parcel vs two interconnected buildings

## Gaps

- HELD footprint one parcel vs two interconnected buildings
- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — HELD footprint one parcel vs two interconnected buildings

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001553 — Lombard Automobile Buildings, Portland**

Verdict: HELD — HELD footprint one parcel vs two interconnected buildings
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos auto showrooms 3st red brick east 6 bays storefronts beltcourse grouped windows
Model: eave 13.0m total 14.2m roof flat, rooted in Overture footprint/GERS 8da34bd5-04bf-4528-94b0-e7b05680a085, features storefront,beltcourse.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/05001553.py; models/oregon/by-gers/8da34bd5-04bf-4528-94b0-e7b05680a085/model.gltf + metadata.json; renders render1, render2, render3
