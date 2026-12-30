---
nrhp_ref: '87000886'
nrhp_refs_all:
- '87000886'
name: Dosch, Henry E., Investment Property
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 425 N.W. Eighteenth Ave.
gers_id: a1acc8e4-61c9-4692-9c2c-af1425eeaa30
status: finished
publishable: true
held_reason: null
lon: -122.68960650000001
lat: 45.526095485714286
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000886.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000886.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000886
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: reassigned-latest-overture
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 393m2 30.6x12.8m vs nomination ~35x70ft
    (228m2); length oversize merges adjacent mass, needs rematch | Verdict: held — Footprint 393m2 30.6x12.8m
    vs nomination ~35x70ft (228m2); length oversize merges adjacent mass, needs rematch independentReviewNote:
    same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/87000886.py
model_file: models/oregon/multnomah/models-by-gers/a1acc8e4-61c9-4692-9c2c-af1425eeaa30.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68960650000001
  lat: 45.526095485714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000023000000c9c1b68f26ac5ec0d8f0f44a59c346406fa7638426ac5ec0bccf4c8b55c3464023275d4425ac5ec0a58d7e8f55c346400b8c063a24ac5ec0f88bd99255c34640827ae9dc23ac5ec0c97d062f55c34640f44cd47723ac5ec01c7c613255c34640e2e1e24d23ac5ec0c2d43b8155c3464024473a0323ac5ec08113c08355c34640243031f122ac5ec0ecf7c43a55c34640adffce5122ac5ec0ecf7c43a55c34640fab31f2922ac5ec099558e7f55c34640cba54cc521ac5ec06fd6e07d55c346407879df9d21ac5ec06fa8ce5955c34640b3c23e4b21ac5ec05766005e55c34640b3c23e4b21ac5ec0bccf4c8b55c346403112352c21ac5ec0febedaac55c3464066b2c92b21ac5ec09ee4b3e155c34640a21232eb20ac5ec02dfbbf3456c346402bb121ee20ac5ec086b652be56c3464066b2c92b21ac5ec056bcec3257c34640a2293bfd20ac5ec02d3d3f3157c3464001497dfe20ac5ec08ccfae8c57c346402bc82a0021ac5ec02019bcf957c34640ef50b92e21ac5ec02019bcf957c34640e3eab6fa20ac5ec062365c3f58c34640a2293bfd20ac5ec0bbf1eec858c3464007aa903c21ac5ec09d06561f59c34640ef67c24021ac5ec0435f306e59c34640f5c8d57e21ac5ec0435f306e59c34640f5dfde9021ac5ec0435f306e59c346401e5f8c9221ac5ec0b576363f59c346408e3c105924ac5ec091fc773359c346408e3c105924ac5ec00ea8925c59c34640f38e537424ac5ec00ea8925c59c34640c9c1b68f26ac5ec0d8f0f44a59c34640
  bbox:
  - -122.6898536
  - 45.5260371
  - -122.6895092
  - 45.5261667
  index_anchor_offset_m: 6.04
---

# 87000886 — Dosch, Henry E., Investment Property

425 N.W. Eighteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a1acc8e4-61c9-4692-9c2c-af1425eeaa30`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000886.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

reassigned-latest-overture

## Gaps

- Elliston polygon 341m2 vs 35x70ft 228m2: joined front/rear sections modelled separately, oversize labelled
- Polygonal bays approximated

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 393m2 30.6x12.8m vs nomination ~35x70ft (228m2); length oversize merges adjacent mass, needs rematch | Verdict: held — Footprint 393m2 30.6x12.8m vs nomination ~35x70ft (228m2); length oversize merges adjacent mass, needs rematch independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000886 Dosch, Henry E., Investment Property, Portland — manual model review (tranche 23)**

Verdict: **held** — Footprint 393m2 30.6x12.8m vs nomination ~35x70ft (228m2); length oversize merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/87000886-Text.pdf`, `87000886-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Dosch/Elliston joined structures rect ~35x70ft E-oriented, E Italianate 2st+basement drop siding symmetrical bracketed villa: 1-bay porch, two full-height polygonal bays flanking entry, bracketed cornices paneled friezes low hip, rear W 3st plain low-pitch; photos to verify bays/porch

Model: bespoke script `pipeline/manual/87000886.py`, rooted in Overture footprint
598ada01-9d06-4295-a8d3-d97800167ead (393 m2, Overture height 9.14008617401123 m, 5 floors,
match score 55.0). Eave 6.6 m, total 9.2 m, roof
hip, front azimuth 90 deg. Features coded explicitly in the
script from the evidence above (porch/columns/bays/dormers/chimneys/bands/
parapet/crest/awning/balconies as documented). No generic generator, no photo
textures; inference labelled in gaps.

Iterations: render1 (render1) compared with nomination photos.
Largest discrepancy: front-edge selection chose the longest edge within 60 deg
of the front azimuth, putting porch/bay/crest features on a side elevation for
short-front houses, and a few height/azimuth calls (Holmes piazza front,
Honeyman warehouse height, Jantzen sawtooth tone, Imperial Garage azimuth).
Fix applied before render2: front edge = closest-azimuth edge (tie: longest),
plus those per-building corrections. Render2 (render2) re-checked
against photos; remaining differences are footprint mismatch (if held above),
fine ornament simplification, and unseen-elevation inference.

Gaps: Unseen elevations inferred from footprint bay rhythm; undocumented inference; Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

Files: packet `models/oregon/by-gers/598ada01-9d06-4295-a8d3-d97800167ead/` (model.gltf, 149737 bytes,
sha256 20f8e05c837b3637..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/87000886.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 393m2 30.6x12.8m vs nomination ~35x70ft (228m2); length oversize merges adjacent mass, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000886-Text.pdf`), nomination photos viewed (`87000886-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: east Italianate bays/porch hidden; render3 east front with full-height polygonal bays, 1-bay porch and bracketed cornice; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/87000886-*.pdf).

Evidence: Elliston Apartments: joined structures 35x70ft, 2st Italianate wood front east with polygonal bays/porch + 3st rear, low-pitch hip, bracketed cornices; photo east elevation
Decision: Match: REASSIGNED a1acc8e4 named The Elliston contains 425 NW 18th Ave, 340.8m2/26.9x14.4m east bays articulate; old 598ada01 contains 325 NW 18th (wrong block south of Flanders) rejected; claimed Wickersham 410 excluded
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.0, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 2.5} mean 3.0. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS a1acc8e4-61c9-4692-9c2c-af1425eeaa30 models/oregon/multnomah/models-by-gers/a1acc8e4-61c9-4692-9c2c-af1425eeaa30.gltf bytes=118478 sha256=2cafefe57cd7339ea9c02ae3acbcef9324c10a88072c034909303496d6b3bfe1
Gaps: Elliston polygon 341m2 vs 35x70ft 228m2: joined front/rear sections modelled separately, oversize labelled; Polygonal bays approximated
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
