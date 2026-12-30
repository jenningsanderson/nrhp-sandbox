---
nrhp_ref: 02001484
nrhp_refs_all:
- 02001484
name: Clarke--Mossman House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1625 NW 29th Ave.
gers_id: 6c458e43-a305-4ab0-bbe7-30b36b754d2a
status: finished
publishable: true
held_reason: null
lon: -122.71129174438354
lat: 45.53428421536463
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001484.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001484.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001484
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/02001484.py
model_file: models/oregon/multnomah/models-by-gers/6c458e43-a305-4ab0-bbe7-30b36b754d2a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71129174438354
  lat: 45.53428421536463
  method: footprint centroid (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000014000000a42c8da985ad5ec020a633e664c44640aa4885b185ad5ec02bd8eb8266c446402c21698187ad5ec0c069b05f66c4464073e7d37487ad5ec002d53f8864c4464050841e7b87ad5ec07a81a32e63c446406781d14087ad5ec0a400513063c44640a9424d3e87ad5ec05c829dac62c44640792e426788ad5ec00351418f62c44640190f006688ad5ec0fef565c460c446407f677bf486ad5ec0b12a0cdb60c44640142752f586ad5ec07582ecab61c44640df162cd585ad5ec0043dd4b661c4464021d8a7d285ad5ec022fa5a3c61c44640f2b5679684ad5ec075f8b53f61c44640e694809884ad5ec0f804e4a661c446402e3075a183ad5ec00a42c3ac61c44640cf1033a083ad5ec069d4320862c446400a43893b83ad5ec0ec562a0362c446400455a35783ad5ec03211251065c44640a42c8da985ad5ec020a633e664c44640
  bbox:
  - -122.7114504
  - 45.5342031
  - -122.7111348
  - 45.5343784
  index_anchor_offset_m: 0.0
---

# 02001484 — Clarke--Mossman House

1625 NW 29th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6c458e43-a305-4ab0-bbe7-30b36b754d2a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001484.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- East main box + west addition/garage lower lobes; NRHP point 303m offset from address
- Half-timber detail simplified

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001484 — Clarke--Mossman House (Portland)**

Verdict: Held for rematch
Held reason: Footprint 305m2 bbox24.6x19.4m vs Classic Box house+porch (~150m2); merges later garage/master-suite addition; needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: c1893 Colonial Revival Classic Box 2st symmetrical square volume, full-width/wraparound porch, dormers, decorative entrance pediment, paired double-hung sash, weatherboard half-timber/stucco, brick foundation; photo porch + hip + dormer

Model: bespoke `pipeline/manual/02001484.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 305 m2, GERS `6c458e43-a305-4ab0-bbe7-30b36b754d2a`).
Eave 6.4 m, total 9.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
entrance pediment over porch centre; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD packet excluded from manifest by coordinator.

Files: script `pipeline/manual/02001484.py`; packet `models/oregon/by-gers/6c458e43-a305-4ab0-bbe7-30b36b754d2a/model.gltf` +
`metadata.json` (165683 bytes, sha256 acead5ff27ec…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/02001484-Text.pdf), nomination photos viewed (conflation/oregon/cache/02001484-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: held confirmed; buried low gablet raised to pedimented hip dormer per Sec7/photo, porch narrowed. Regenerated bespoke script (no procedural generator), render3 saved: render3.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/02001484-*.pdf).

Evidence: c1893 Colonial Revival Classic Box 2st symmetrical square volume facing east, full-width/wraparound porch, hip dormers, entrance pediment, paired sash, weatherboard half-timber/stucco; photo porch+hip+dormer; later garage/master-suite addition west/south
Decision: Match: Old 6c458e43 contains 1625 NW 29th Ave (NRHP point 303m east, offset), articulated 305m2: east main-box lobe + west/north addition lobes; model main at full height, additions lower; claimed d28d082f excluded
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 6c458e43-a305-4ab0-bbe7-30b36b754d2a models/oregon/multnomah/models-by-gers/6c458e43-a305-4ab0-bbe7-30b36b754d2a.gltf bytes=89355 sha256=75256054103e8867bd8b9396962a9827ab6728aa8368dddc54212168f1083bf7
Gaps: East main box + west addition/garage lower lobes; NRHP point 303m offset from address; Half-timber detail simplified
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
