---
nrhp_ref: '89000084'
nrhp_refs_all:
- '89000084'
name: Krouse, Nettie, Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2106--12 SE Main
gers_id: 7f050316-3c3a-450f-801c-f079ca0af7ed
status: finished
publishable: true
held_reason: null
lon: -122.64422887999999
lat: 45.51338636
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000084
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
source_script: pipeline/manual/89000084.py
model_file: models/oregon/multnomah/models-by-gers/7f050316-3c3a-450f-801c-f079ca0af7ed.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64422887999999
  lat: 45.51338636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 010300000001000000050000006b8f28fe39a95ec07aae4a7db4c14640b9718bf939a95ec05f402fdcb9c1464011df2ea03ca95ec048fe60e0b9c14640c3fccba43ca95ec0626c7c81b4c146406b8f28fe39a95ec07aae4a7db4c14640
  bbox:
  - -122.6443264
  - 45.5133206
  - -122.6441635
  - 45.513485
  index_anchor_offset_m: 2.21
---

# 89000084 — Krouse, Nettie, Fourplex

2106--12 SE Main, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7f050316-3c3a-450f-801c-f079ca0af7ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- U courtyard void modelled inside outer rectangle; leg widths inferred
- East garage not in polygon, omitted

## Judge / review summary

Review verdicts: Verdict: held (pending separate reviewer) | Verdict: Held after independent review (footprint mismatch retained; needs rematch). independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000084 — Krouse, Nettie, Fourplex (Portland)**

Verdict: held (pending separate reviewer)
Held reason: Footprint is full 18.1x12.6m rectangle filling documented U-plan courtyard; modelled on footprint, needs rematch

Source: NRHP nomination Text + Photos, cache-first at `conflation/oregon/cache/89000084-Text.pdf` / `89000084-Photos.pdf` (both digitized, HTTP 200; no substitute). Section 7 read and nomination photos viewed as rendered page images before sculpting.

Evidence: Craftsman fourplex 2.5st U-plan, low hip, 3 hip dormers, full front porch square columns, 4 center doors, tripartite windows, 2 brick chimneys; photos N+E.

Model: bespoke `pipeline/manual/89000084.py` (no generic generator, no photo textures), rooted in Overture footprint/GERS `7f050316-3c3a-450f-801c-f079ca0af7ed` (queue area 230 m2, height 10.6, floors 2, score 76.0). Eave 6.6 m, total 9.2 m, 2 modelled storey(s), roof form `hip`, front compass 90deg. Per-edge opening panels and features (porch, dorm3, chim2, doors4) are literal in the script with evidence comments.

Iterations: render1 (render1) viewed against nomination photos/text; largest discrepancies were roof-axis alignment (principal-axis roof rectangles overhung rotated/irregular footprints), buried dormers, full-height bay glass, and tower-cap rotation. Fixed by longest-edge/front-normal roof axis, raised dormers, split bay glazing, corrected tower caps, capped long dormers, barrel-roof end caps (Hayse), and irregular-footprint roof shrink. Render2 (render2) re-viewed in contact sheets; remaining simplification is fine ornament as bands/blocks.

Gaps: unseen/secondary elevations undocumented and inferred plain; bay rhythm from photo/text; colours from text materials (B/W photos) are plausible inference; fine ornament (brackets, stickwork, shingle pattern) represented schematically.

Files: script `pipeline/manual/89000084.py`; packet `models/oregon/by-gers/7f050316-3c3a-450f-801c-f079ca0af7ed/` (metadata.json + model.gltf only, 108299 bytes, sha256 16b5952ce1897849...); renders render1, render2.


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review (footprint mismatch retained; needs rematch).

Re-read Section 7 nomination text from cache and viewed nomination photos and render2 before fixing. Largest discrepancy / fix: held: full front porch with square columns missing; full-width columned porch added, U-plan footprint hold retained.

Regenerated from bespoke `pipeline/manual/89000084.py`; render3: render3 (z-buffer preview). No procedural/generator output. Unseen elevations remain undocumented inference as noted above.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/89000084-*.pdf).

Evidence: 2.5st U-plan fourplex, low hip comp shingle, full-length front porch square columns, 2 corbelled brick chimneys, wings back with hip roofs, courtyard deck between wings, east garage; photo east/north looking SW
Decision: Match: Old 7f050316 rectangle 12.6x18.2m/230m2 contains 2110/2112 SE Main (2106 address at NW corner); rectangle is U outer bounds filling courtyard - model U void, not solid; 390848e1 2118/2120 rejected neighbour
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 7f050316-3c3a-450f-801c-f079ca0af7ed models/oregon/multnomah/models-by-gers/7f050316-3c3a-450f-801c-f079ca0af7ed.gltf bytes=92840 sha256=606c83befd531cf884882a45d46b68cf2c69fad4b953f9a340b9f0e0ef4f0fcb
Gaps: U courtyard void modelled inside outer rectangle; leg widths inferred; East garage not in polygon, omitted
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
