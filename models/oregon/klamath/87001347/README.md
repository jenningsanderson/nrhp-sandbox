---
nrhp_ref: '87001347'
nrhp_refs_all:
- '87001347'
name: Crater Lake Superintendent's Residence
state: oregon
county: Klamath
county_slug: klamath
city: Crater Lake National Park
address: Munson Valley
gers_id: 49ec490e-630a-4ff4-81f8-d879b52b1dc2
status: finished
publishable: true
held_reason: null
lon: -122.13748776923077
lat: 42.90022265384615
eave_height_m: 2.9
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001347
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001347.py
model_file: models/oregon/klamath/models-by-gers/49ec490e-630a-4ff4-81f8-d879b52b1dc2.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -122.13748776923077
  lat: 42.90022265384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000085a7a157cd885ec0e19fadde3c734540c14c254dcd885ec0178b95873b734540b5b574bbcd885ec0dcce08803b734540de1d19abcd885ec0cbdf185d397345405bfae131cd885ec0069ca5643973454032642b1ecd885ec04f26c9ce36734540d9942bbccb885ec0025b6fe536734540cd8a4dd0cb885ec0364e5480397345406eb3c23ecb885ec09b898e89397345407aebb24ecb885ec01dbe96a13b7345401596d3f9cb885ec08e03af963b734540a450bb04cc885ec093d453f53c73454085a7a157cd885ec0e19fadde3c734540
  bbox:
  - -122.1375569
  - 42.9001101
  - -122.1374051
  - 42.9002978
  index_anchor_offset_m: 0.56
---

# 87001347 — Crater Lake Superintendent's Residence

Munson Valley, Crater Lake National Park, Klamath County, Oregon.

Status **finished**. GERS `49ec490e-630a-4ff4-81f8-d879b52b1dc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cross-plan footprint composed as centre+N/S wing volumes within envelope; boulder coursing not modelled
- Render1: chimney towered over roof and dormers buried - chimney slimmed/lowered, dormers enlarged

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001347 Crater Lake Superintendent's Residence — REVIEW**

Status: **publishable**

Evidence: Text+Photos read/viewed. Battered stone 1st story, steep shingle gables, board-batten gable ends, dormers, shed dormer, rubble chimney, terrace. Cross footprint composed centre+N/S wings.

Iteration (render1 -> render2, vs photo): Render1 chimney towered, dormers buried; slimmed/lowered chimney, enlarged dormers.

Gaps/held: Boulder coursing not modelled.

Script: `pipeline/manual/87001347.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Near-black roof slab and pale smooth stone vs photo weathered light shingles over boulder walls; ridges/chimney too tall.

Fix: Lightened shingle roof, darkened stone/wood, lowered ridges (7.4/7.0/6.0->6.9/6.5/5.4) and chimney to 7.45m. Reran `python3 pipeline/manual/87001347.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
