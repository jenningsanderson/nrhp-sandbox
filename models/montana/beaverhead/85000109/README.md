---
nrhp_ref: '85000109'
nrhp_refs_all:
- '85000109'
name: Barrett Hospital
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: Chapman and S. Atlantic Sts.
gers_id: e928db54-f450-40e1-b67a-79401530f840
status: finished
publishable: true
held_reason: null
lon: -112.64258772222223
lat: 45.207362044444444
eave_height_m: null
total_height_m: 6.662670612335205
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000109
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: L-shaped Overture footprint (42.3x25.4m, SW notch) followed as-is; text calls building
    rectangular - notch may merge/exclude ancillary massing, flagged.
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000109.py
model_file: models/montana/beaverhead/models-by-gers/e928db54-f450-40e1-b67a-79401530f840.gltf
index: models/montana/beaverhead/index.yaml
anchor:
  lon: -112.64258772222223
  lat: 45.207362044444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000900000075e8f4bc1b295cc09dc2a5be879a4640f27c06d41b295cc0994869368f9a46400b47eb0324295cc0b76114048f9a4640052bf3fb23295cc0e2a47a7c8c9a46408260449124295cc08ea61f798c9a46401d250a8824295cc0e3defc86899a464044e5ba841e295cc078cce5ab899a46406748707e1e295cc0fccadead879a464075e8f4bc1b295cc09dc2a5be879a4640
  bbox:
  - -112.6428569
  - 45.2072656
  - -112.642318
  - 45.2074955
  index_anchor_offset_m: 32.93
---

# 85000109 — Barrett Hospital

Chapman and S. Atlantic Sts., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `e928db54-f450-40e1-b67a-79401530f840`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000109.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

L-shaped Overture footprint (42.3x25.4m, SW notch) followed as-is; text calls building rectangular - notch may merge/exclude ancillary massing, flagged.

## Gaps

- Overture heightM 6.66 rejected for basement+2 floors+attic; eave/ridge by photo proportion
- Brick colour inferred (nomination photos B&W)
- Fire escape simplified to landings/posts; dormer count 3+3 per text 'six dormer windows'
- Solarium glass-brick band simplified; interior not modelled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000109 Barrett Hospital, Dillon — manual review**

Photo viewpoint compared: North front photo1 / south back photo5 / west photo3. Nomination Text+Photos PDFs read/viewed 2026-12-24 (cache conflation/batch2/cache/85000109-Text.pdf, 85000109-Photos.pdf).

Iterations: Render1: builder gable-infill triangle covered east facade, dormers buried. Render2: custom E-W gable roof + SE wing slope, north arched entrance. Render3: dormers enlarged/moved out of slope (3N+3S per text).

Note: shared render() is a painter's-algorithm preview; diagonal wall triangles can cover openings in the PNG that are correctly placed in the glTF (depth-buffered viewers render them fine).

Remaining gaps: Overture height 6.66 rejected (basement+2+attic); L-footprint vs text 'rectangular'; brick colour inferred B&W; fire escape/solarium simplified.

### Independent review (render3) — FIXED, pass with gaps
Re-read Section 7, viewed all photo pages (north front, west gable/fire escape, south back/solarium) vs render2. Largest discrepancies: roof pitch far too shallow vs photo, dormers buried/tiny, entrance porch slab wrong, bowtie openings (shared builder). Fixed: ridge 13.2→14.8m, dormers enlarged and moved proud of slopes (3N+3S per text), entrance pilasters, chimney slimmed; openings now single quads via shared builder. Render3 viewed: north facade, dormers, white band, basement row read correctly. Remaining: L-footprint vs text "rectangular", heightM 6.66 rejected, brick colour inferred (B&W), solarium/fire escape simplified.
