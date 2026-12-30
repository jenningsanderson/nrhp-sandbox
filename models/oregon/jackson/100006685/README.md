---
nrhp_ref: '100006685'
nrhp_refs_all:
- '100006685'
name: Holmes, Harry and Eleanor, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 217 South Modoc Ave.
gers_id: 45e6ca30-e18c-42d0-9f20-0b7b750c6ae5
status: held
publishable: false
held_reason: HELD footprint 790m2/58pts merged hospice wing+garage oversize
lon: -122.8396882
lat: 42.324741
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006685
quality:
  verdict: held
  held_reason: HELD footprint 790m2/58pts merged hospice wing+garage oversize
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 790m2/58pts merged hospice wing+garage oversize
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — HELD footprint 790m2/58pts merged hospice wing+garage
    oversize'
sculpt: sculpt.py
source_script: pipeline/manual/100006685.py
model_file: models/oregon/jackson/models-by-gers/45e6ca30-e18c-42d0-9f20-0b7b750c6ae5.gltf
index: models/oregon/jackson/index.yaml
---

# 100006685 — Holmes, Harry and Eleanor, House

217 South Modoc Ave., Medford, Jackson County, Oregon.

Status **held** — held: HELD footprint 790m2/58pts merged hospice wing+garage oversize. GERS `45e6ca30-e18c-42d0-9f20-0b7b750c6ae5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006685.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 790m2/58pts merged hospice wing+garage oversize

## Gaps

- HELD footprint 790m2/58pts merged hospice wing+garage oversize
- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — HELD footprint 790m2/58pts merged hospice wing+garage oversize

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100006685 — Holmes, Harry and Eleanor, House, Medford**

Verdict: HELD — HELD footprint 790m2/58pts merged hospice wing+garage oversize
Source: SUBSTITUTE labelled (NPS nomination not digitized/blank): https://heritagedata.prd.state.or.us/historic/index.cfm?do=main.loadFile&load=NR_Noms/SG100006685.pdf
Evidence: SUBSTITUTE Oregon SHPO nomination PDF: 1939 Paul R Williams Georgian/Colonial Revival 2st stucco masonry, 1st garage wing, pedimented column portico, stucco chimneys
Model: eave 6.2m total 8.2m roof hip, rooted in Overture footprint/GERS 45e6ca30-e18c-42d0-9f20-0b7b750c6ae5, features portico4,chim2.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/100006685.py; models/oregon/by-gers/45e6ca30-e18c-42d0-9f20-0b7b750c6ae5/model.gltf + metadata.json; renders render1, render2, render3
