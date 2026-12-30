---
nrhp_ref: '07001261'
nrhp_refs_all:
- '07001261'
name: Pearson Mortuary
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 301 NE Knott St.
gers_id: e870f667-9fbe-4f41-822a-970ec7e1b3b9
status: finished
publishable: true
held_reason: null
lon: -122.66296313076924
lat: 45.54212277692307
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001261
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 609m2 merges single-story mortuary with detached
    contributing garage at NE corner into one mass; modelled on footprint, needs split/rematch | Verdict:
    Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3
    (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/07001261.py
model_file: models/oregon/multnomah/models-by-gers/e870f667-9fbe-4f41-822a-970ec7e1b3b9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66296313076924
  lat: 45.54212277692307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000d000000b164332c6baa5ec05841672d60c5464034e72a276baa5ec07e607df266c54640cf914bd26baa5ec0132054f366c54640a5129ed06baa5ec0e24dc81869c54640c8e248b16daa5ec0a18c4c1b69c54640f261f6b26daa5ec066f09cd266c54640cdc75ae86faa5ec0baeef7d566c5464056664aeb6faa5ec0217e593563c546409cca582371aa5ec04afd063763c54640fce99a2471aa5ec0ec9ee17261c54640bb2e579a6faa5ec02d605d7061c5464050ee2d9b6faa5ec0fe3d1d3460c54640b164332c6baa5ec05841672d60c54640
  bbox:
  - -122.6631557
  - 45.5419976
  - -122.6627901
  - 45.5422701
  index_anchor_offset_m: 2.13
---

# 07001261 — Pearson Mortuary

301 NE Knott St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e870f667-9fbe-4f41-822a-970ec7e1b3b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001261.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main/garage/addition lobes modelled at separate heights in one shared polygon
- Balustrade railing simplified

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 609m2 merges single-story mortuary with detached contributing garage at NE corner into one mass; modelled on footprint, needs split/rematch | Verdict: Held for rematch after independent review. independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001261 — Pearson Mortuary (Portland)**

Verdict: HELD — Footprint 609m2 merges single-story mortuary with detached contributing garage at NE corner into one mass; modelled on footprint, needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1st Neoclassical red brick white quoining, low-pitch gable symmetrical massed plan, Tuscan porch columns turned-balustrade roof railing, south entrance facade, detached hip garage NE; photo south facade

Model: bespoke `pipeline/manual/07001261.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 609 m2, GERS `e870f667-9fbe-4f41-822a-970ec7e1b3b9`).
Eave 4.6 m, total 7.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: low gable over merged mortuary+garage read flat; ridge raised, held retained. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/07001261.py`; packet `models/oregon/by-gers/e870f667-9fbe-4f41-822a-970ec7e1b3b9/model.gltf` +
`metadata.json` (98368 bytes, sha256 5e4a0292b95d…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: held mortuary roof was gable fan not sloping hip with four dormers, and full Tuscan porch was a slab; hip overlay, dormers, full columned porch with roof railing and white quoins added (still held).

Regenerated from bespoke `pipeline/manual/07001261.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/07001261-*.pdf).

Evidence: 1st/1.5st Neoclassical red brick white quoining, low hip symmetrical massed plan, Tuscan porch columns + balustrade railing south entrance, west weatherboard addition, detached hip garage NE; photo south facade
Decision: Match: Old e870f667 named Knott Street Dermatology contains 301 NE Knott, stepped 608m2: main south block 22.7x22.5m + north garage lobe + SW addition lobe articulate separately - model each at own height, not uniform volume
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.5} mean 3.3. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS e870f667-9fbe-4f41-822a-970ec7e1b3b9 models/oregon/multnomah/models-by-gers/e870f667-9fbe-4f41-822a-970ec7e1b3b9.gltf bytes=60204 sha256=15d0b952d9fb5561546677330db83b234934d96ebf50e9a529dc3f058156699a
Gaps: Main/garage/addition lobes modelled at separate heights in one shared polygon; Balustrade railing simplified
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
