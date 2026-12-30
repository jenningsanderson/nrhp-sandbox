---
nrhp_ref: '91000145'
nrhp_refs_all:
- '91000145'
name: Murphy, Paul C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3574 E. Burnside St.
gers_id: c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7
status: finished
publishable: true
held_reason: null
lon: -122.62592914444446
lat: 45.52285523333333
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000145
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 279m2/28x19m oversize vs 50x26ft house (121m2);
    merges garage/terraces/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch
    after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot
    spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/91000145.py
model_file: models/oregon/multnomah/models-by-gers/c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62592914444446
  lat: 45.52285523333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000009000000a5f386a00fa85ec0f353c14debc2464099e9a8b40fa85ec0e1a018b4ebc24640955286600ba85ec0f80ac160edc2464059654bfb0ba85ec02683ed71f0c24640b644d37e10a85ec044a2d0b2eec24640b0e3bf4010a85ec0d4be1479edc24640c24b153111a85ec04badf71bedc246404544d6bf10a85ec0a0cb2fdeeac24640a5f386a00fa85ec0f353c14debc24640
  bbox:
  - -122.6260493
  - 45.5227926
  - -122.6256944
  - 45.5229628
  index_anchor_offset_m: 5.34
---

# 91000145 — Murphy, Paul C., House

3574 E. Burnside St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Polygon 279m2 vs 121m2 house: central lobe delineated along long axis, terrace/garage extra excluded
- Jerkinhead/multi-gable simplified

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 279m2/28x19m oversize vs 50x26ft house (121m2); merges garage/terraces/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000145 — Murphy, Paul C., House (Portland)**

Verdict: HELD — Footprint 279m2/28x19m oversize vs 50x26ft house (121m2); merges garage/terraces/extra mass, modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Arts&Crafts stucco 50x26ft, steep multi-gable jerkinhead main elevation, small gabled dormers front/rear, multi-light casements, glassed east porch; photo front elevation camera south

Model: bespoke `pipeline/manual/91000145.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 279 m2, GERS `c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7`).
Eave 6.8 m, total 11.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: steep jerkinhead read shallow over held oversize footprint; ridge raised, dormers enlarged. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000145.py`; packet `models/oregon/by-gers/c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7/model.gltf` +
`metadata.json` (242124 bytes, sha256 3935131d2206…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: held jerkinhead multi-gable roof read as low fan; steep front jerkinhead gablet, enlarged gabled dormers and glassed porch added (still held).

Regenerated from bespoke `pipeline/manual/91000145.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/91000145-*.pdf).

Evidence: 2.5st Arts&Crafts stucco 50x26ft long front north, steep multi-gable jerkinhead, small gabled dormers, multi-light casements, glassed east porch, rear terrace; photo front camera south
Decision: Match: Old c2fd9152 contains 3574 E Burnside, rotated 27.7x19m/279m2 vs 15.2x7.9m house; delineated central main lobe along polygon long axis, east glass porch + west/terrace extra mass low; neighbours 3608/35 Laurelhurst rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.5} mean 3.0. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7 models/oregon/multnomah/models-by-gers/c2fd9152-cf11-4766-8f1b-d6e4cf2ba3c7.gltf bytes=80349 sha256=23936993c558519f8809f42d173d8c4ccb8e8e9bc8565dbf75852a7348648ffb
Gaps: Polygon 279m2 vs 121m2 house: central lobe delineated along long axis, terrace/garage extra excluded; Jerkinhead/multi-gable simplified
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
