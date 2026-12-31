---
nrhp_ref: '96001327'
name: Wait Block
state: vermont
county: Bennington
city: Manchester
address: Near jct. of Main and Bonnet Sts., Manchester Center Village
gers_id: ac73b79e-cc11-4174-bf3d-b77ce0b41538
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Rear 4-story fire-stair
  wing with arched stair windows/fire-escape landings, asymmetrically arcaded north facade with marble
  keystones/sills, stepped corbeled parapet and recessed four-light storefront fix the stage-3 missing-wing/arcade
  discrepancy with no massing regression; still held because the fire-stair wing reads as a plain trim-material
  slab rather than clapboard, storefront/arcade detail is plain planes, and the footprint merges brick
  block and rear wing.
lon: -73.0562224
lat: 43.17689266666667
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001327
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Rear 4-story fire-stair
    wing with arched stair windows/fire-escape landings, asymmetrically arcaded north facade with marble
    keystones/sills, stepped corbeled parapet and recessed four-light storefront fix the stage-3 missing-wing/arcade
    discrepancy with no massing regression; still held because the fire-stair wing reads as a plain trim-material
    slab rather than clapboard, storefront/arcade detail is plain planes, and the footprint merges brick
    block and rear wing.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
footprint_problem: footprint merges brick block and rear fire-stair wing; abutting row buildings excluded
sculpt: sculpt.py
anchor:
  lon: -73.0562224
  lat: 43.17689266666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000cfdd0951994352c08dee2076a6964540c2120f289b4352c094b1906fa596454016fa60199b4352c0a08d5c37a59645405e9555229a4352c054e81780a1964540522f53ee994352c08a8b48b9a09645405ffa4d17984352c0ef0802bfa1964540d0420246974352c0bf0e9c33a2964540a0d2d226984352c0ab21718fa59645403bdcb353984352c046cc913aa69645409a12ff66984352c0b711aa2fa696454070067fbf984352c06aea2bfea5964540ff339424994352c076c6f7c5a5964540cfdd0951994352c08dee2076a6964540
  bbox:
  - -73.056345
  - 43.1767799
  - -73.056108
  - 43.176955
publishable: false
---

# 96001327 — Wait Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 d2a48c0f751c32bd9ffc2d3c4e1a2348), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Vernacular Italianate block: 3-story (+ rear basement) 4x3-bay flat-roofed load-bearing brick, marble trim, asymmetrically arcaded north facade, corbeled parapet (Sec.7).
- Storefront with recessed double-leaf centre entrance flanked by large four-light display windows; segmental-arched openings with marble sills/keystones; rear 4-story clapboard fire-stair wing.

## Match decision

matched score 90, point-in-footprint; Overture name 'Berkshire Bank' is current use. Footprint problem: footprint merges brick block and rear fire-stair wing; abutting row buildings excluded.
Anchor = footprint ring vertex-mean (-73.0562224, 43.17689266666667), never the NRHP point.
Eave 11.4m, total 12.6m; Overture height None.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.0,
footprint_fit 3.0). Largest discrepancy: Rear 4-story clapboard fire-stair wing is missing; asymmetrically arcaded north facade, marble trim/keystones, corbeled parapet and recessed storefront with four-light display windows are uniform rectangles and plain bands.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Missing rear 4-story clapboard fire-stair wing added with stacked arched stair windows and fire-escape landings/rails, north facade rebuilt as asymmetrically arcaded upper floors with marble keystones and sills, stepped corbeled parapet added, and the storefront recessed with four-light display windows (mullioned) flanking the centre entrance.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 d2a48c0f751c32bd9ffc2d3c4e1a2348). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
