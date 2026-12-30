---
nrhp_ref: '90000369'
nrhp_refs_all:
- '90000369'
name: Jacobberger, Josef, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1502 SW. Upper Hall St.
gers_id: 493454be-09a6-454f-8d91-3a715d2678b0
status: finished
publishable: true
held_reason: null
lon: -122.69206776666667
lat: 45.512589606666666
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000369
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
source_script: pipeline/manual/90000369.py
model_file: models/oregon/multnomah/models-by-gers/493454be-09a6-454f-8d91-3a715d2678b0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69206776666667
  lat: 45.512589606666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000342b80ce49ac5ec08664b7859dc1464050f63bb94bac5ec03ee0cb8e9ec1464074b515fb4bac5ec0f7d7e19e9dc146406e23545f4cac5ec0c17c68d59dc1464020b41ebe4cac5ec03929cc7b9cc14640eba05c644cac5ec01581fb4b9cc1464080773c774cac5ec0fee208089cc146404a95287b4bac5ec0cea623809bc146408651b5824bac5ec033b44b659bc14640c91b052d49ac5ec0f3542c239ac146400a6a53d048ac5ec03fec3b759bc14640a5e6615749ac5ec0d40737be9bc1464004aa7f1049ac5ec0bc07e8be9cc14640b1bf91e549ac5ec0628ed4319dc14640342b80ce49ac5ec08664b7859dc14640
  bbox:
  - -122.692184
  - 45.5125164
  - -122.6919442
  - 45.5126513
  index_anchor_offset_m: 0.51
---

# 90000369 — Jacobberger, Josef, House

1502 SW. Upper Hall St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `493454be-09a6-454f-8d91-3a715d2678b0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000369.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000369 — Jacobberger, Josef, House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Arts Crafts gray shingles steep double cross gables cantilever bay brackets recessed entry porch 2st balcony
Model: eave 6.2m total 9.8m roof gable, rooted in Overture footprint/GERS 493454be-09a6-454f-8d91-3a715d2678b0, features bay2,porch,balcony.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/90000369.py; models/oregon/by-gers/493454be-09a6-454f-8d91-3a715d2678b0/model.gltf + metadata.json; renders render1, render2, render3
