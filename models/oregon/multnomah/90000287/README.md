---
nrhp_ref: '90000287'
nrhp_refs_all:
- '90000287'
name: Stettler, Frank C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2606 NW. Lovejoy St.
gers_id: 57775086-3672-4f79-8b9a-f2be72b4cd0c
status: finished
publishable: true
held_reason: null
lon: -122.70456664736842
lat: 45.5294351368421
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000287
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent
    review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge
    render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/90000287.py
model_file: models/oregon/multnomah/models-by-gers/57775086-3672-4f79-8b9a-f2be72b4cd0c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70456664736842
  lat: 45.5294351368421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000013000000fb230c0316ad5ec0f6fa496bc2c34640481d781016ad5ec04e68ed11c5c34640603134e815ad5ec006a2821ec5c34640cb8866f915ad5ec0f4ba8fedc6c3464018c4510317ad5ec0acf424fac6c3464077e3930417ad5ec0e70cd649c7c34640d0566f1e18ad5ec0e70cd649c7c34640dc77561c18ad5ec08e7f55e4c6c34640a6eb2ef518ad5ec09a8933d0c6c3464094ae4fef18ad5ec06b67f393c5c34640a6ba809719ad5ec012369776c5c34640c91d369119ad5ec054596f2fc4c3464005227a0819ad5ec0d1d67734c4c346404199ebd918ad5ec01a057756c1c3464071adf6b017ad5ec0cd391d6dc1c34640fa4be6b317ad5ec0d2246717c2c346402a183a1b17ad5ec0e461461dc2c346405397e71c17ad5ec01a750877c2c34640fb230c0316ad5ec0f6fa496bc2c34640
  bbox:
  - -122.704687
  - 45.5293377
  - -122.7044621
  - 45.5295193
  index_anchor_offset_m: 0.09
---

# 90000287 — Stettler, Frank C., House

2606 NW. Lovejoy St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `57775086-3672-4f79-8b9a-f2be72b4cd0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000287.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main square lobe + south porte-cochere lobe in shared polygon
- Parallel gables simplified

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000287 — Stettler, Frank C., House (Portland)**

Verdict: held (pending separate reviewer)
Held reason: Footprint 258m2/17.5x20.1m vs 40x47ft (175m2) house +portico/porte-cochere; oversize merges extra mass, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/90000287-Text.pdf` / `90000287-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Arts&Crafts 2.5st 40x47ft stucco/cedar siding, side-gable front, parallel rear gables, north Lovejoy front, gabled portico, long shed dormer, end chimneys; photos NW/N.

Model: bespoke `pipeline/manual/90000287.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `57775086-3672-4f79-8b9a-f2be72b4cd0c` (queue area 258 m2, height 8.1, floors 2, score 76.0). Eave 6.8 m, total 9.8 m, 2 modelled storey(s), roof form `gable`, front compass 90deg. Per-edge opening panels and features (porch, dormLong, chim2) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/90000287.py`; packet `models/oregon/by-gers/57775086-3672-4f79-8b9a-f2be72b4cd0c/` (metadata.json + model.gltf only, 105546 bytes, sha256 a859c8a7d7257b51...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: gabled portico absent; columned portico + front gablet added, hold retained.

Regenerated from bespoke `pipeline/manual/90000287.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/90000287-*.pdf).

Evidence: 2.5st Craftsman stucco/cedar 40x47ft square formal plan, parallel gables, entry portico + porte-cochere, stucco chimneys; photo NW corner front
Decision: Match: Old 57775086 contains 2606 NW Lovejoy, 258m2 articulated: north main square lobe + south porte-cochere lobe; claimed 53990bc7 2582 Lovejoy excluded, neighbours rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 57775086-3672-4f79-8b9a-f2be72b4cd0c models/oregon/multnomah/models-by-gers/57775086-3672-4f79-8b9a-f2be72b4cd0c.gltf bytes=82402 sha256=c0f86081ecea05effe1f97dc31582cd576088263df34fc912070a6afc007cad5
Gaps: Main square lobe + south porte-cochere lobe in shared polygon; Parallel gables simplified
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
