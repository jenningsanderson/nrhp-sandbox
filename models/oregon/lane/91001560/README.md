---
nrhp_ref: '91001560'
nrhp_refs_all:
- '91001560'
name: Lane County Farmers' Union Cooperative Wholesalers' Association Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 532 Olive St.
gers_id: 53d3e209-efa8-464e-83f8-d1abe70dbfe8
status: finished
publishable: true
held_reason: null
lon: -123.09494426
lat: 44.05393398
eave_height_m: 5.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001560
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/91001560.py
model_file: models/oregon/lane/models-by-gers/53d3e209-efa8-464e-83f8-d1abe70dbfe8.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09494426
  lat: 44.05393398
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000005000000aca8667b19c65ec0a6a84423e906464017e98f7a19c65ec02033068ce4064640dd499fb10ac65ec008f13790e4064640720976b20ac65ec024264d28e9064640aca8667b19c65ec0a6a84423e9064640
  bbox:
  - -123.0953053
  - 44.0538497
  - -123.0944027
  - 44.0539904
  index_anchor_offset_m: 7.38
---

# 91001560 — Lane County Farmers' Union Cooperative Wholesalers' Association Building

532 Olive St., Eugene, Lane County, Oregon.

Status **finished**. GERS `53d3e209-efa8-464e-83f8-d1abe70dbfe8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001560.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001560 — Lane County Farmers' Union Cooperative Wholesalers' Association Building, Eugene**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos shiplap agricultural parapet elevator shafts sheds east store front long rectangle
Model: eave 5.2m total 6.8m roof flat, rooted in Overture footprint/GERS 53d3e209-efa8-464e-83f8-d1abe70dbfe8, features shafts,storefront,parapet.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/91001560.py; models/oregon/by-gers/53d3e209-efa8-464e-83f8-d1abe70dbfe8/model.gltf + metadata.json; renders render1, render2, render3
