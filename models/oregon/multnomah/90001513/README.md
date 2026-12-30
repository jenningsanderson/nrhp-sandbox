---
nrhp_ref: '90001513'
nrhp_refs_all:
- '90001513'
name: Irvington Tennis Club
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2131 NE Thompson St.
gers_id: 97158be4-caac-42d9-8dd0-675a8f71bf62
status: held
publishable: false
held_reason: HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft
lon: -122.6438557
lat: 45.5394066
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001513
quality:
  verdict: held
  held_reason: HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — HELD footprint 3183m2 includes courts/1957 addition
    vs historic 100x60ft'
sculpt: sculpt.py
source_script: pipeline/manual/90001513.py
model_file: models/oregon/multnomah/models-by-gers/97158be4-caac-42d9-8dd0-675a8f71bf62.gltf
index: models/oregon/multnomah/index.yaml
---

# 90001513 — Irvington Tennis Club

2131 NE Thompson St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft. GERS `97158be4-caac-42d9-8dd0-675a8f71bf62`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001513.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft

## Gaps

- HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft
- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001513 — Irvington Tennis Club, Portland**

Verdict: HELD — HELD footprint 3183m2 includes courts/1957 addition vs historic 100x60ft
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos 1912 Craftsman 2st painted shingles low hip/gable multipane double doors south
Model: eave 6.2m total 8.6m roof hip, rooted in Overture footprint/GERS 97158be4-caac-42d9-8dd0-675a8f71bf62, features porch,chim1.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/90001513.py; models/oregon/by-gers/97158be4-caac-42d9-8dd0-675a8f71bf62/model.gltf + metadata.json; renders render1, render2, render3
