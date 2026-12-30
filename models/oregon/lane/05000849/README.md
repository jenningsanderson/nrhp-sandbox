---
nrhp_ref: 05000849
nrhp_refs_all:
- 05000849
name: Lowell Grange
state: oregon
county: Lane
county_slug: lane
city: Lowell
address: 51 E 2nd St.
gers_id: b480c434-69c7-4d32-9398-f11825e90c07
status: finished
publishable: true
held_reason: null
lon: -122.7828817090909
lat: 43.92111127272727
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000849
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
source_script: pipeline/manual/05000849.py
model_file: models/oregon/lane/models-by-gers/b480c434-69c7-4d32-9398-f11825e90c07.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -122.7828817090909
  lat: 43.92111127272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000746f8fef1cb25ec023827170e9f54540fd0d7ff21cb25ec0794abd5de5f54540c8a1348a1bb25ec0ba0b395be5f545409301a08a1bb25ec097d931bfe4f5454034d18cea19b25ec0d89aadbce4f545406a7121ea19b25ec09cc47b69e5f545408993a06417b25ec0b4064a65e5f54540ca541c6217b25ec0002258b0e8f545404622d9c81ab25ec07d9f60b5e8f54540b16202c81ab25ec0d083166de9f54540746f8fef1cb25ec023827170e9f54540
  bbox:
  - -122.7830168
  - 43.921043
  - -122.7826772
  - 43.9211865
  index_anchor_offset_m: 2.79
---

# 05000849 — Lowell Grange

51 E 2nd St., Lowell, Lane County, Oregon.

Status **finished**. GERS `b480c434-69c7-4d32-9398-f11825e90c07`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000849.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000849 — Lowell Grange, Lowell**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Craftsman school 1st hip gable broad eaves front gable porch posts chimney wood
Model: eave 3.6m total 6.0m roof hip, rooted in Overture footprint/GERS b480c434-69c7-4d32-9398-f11825e90c07, features gableporch,chim1.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/05000849.py; models/oregon/by-gers/b480c434-69c7-4d32-9398-f11825e90c07/model.gltf + metadata.json; renders render1, render2, render3
