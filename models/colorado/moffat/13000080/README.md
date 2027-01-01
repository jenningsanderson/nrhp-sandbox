---
nrhp_ref: 13000080
name: Lay School
state: colorado
county: moffat
city: Lay
address: 7 Eddy Ave.
gers_id: 19e26176-e61e-49b8-959d-a0dfef80ce55
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.88191348333334
lat: 40.52748831666667
eave_height_m: 3.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000080
sculpt: sculpt.py
anchor:
  lon: -107.88191348333334
  lat: 40.52748831666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000858b266170f85ac0b50aac2d86434440136ee81c72f85ac098c3ee3b864344406c883b2872f85ac0c925e9f5824344407995b54d71f85ac0222933ef824344403dd9284671f85ac033182312854344406d49586570f85ac08c1b6d0b85434440858b266170f85ac0b50aac2d86434440
  bbox:
  - -107.8819676
  - 40.5274333
  - -107.8818591
  - 40.527534
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000080 — Lay School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest match. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only (Photos PDF placeholder).

## Evidence (Section 7 read; Photos PDF viewed where digitized)

L-shaped wood-frame school three components: original one-room 24x16ft lap siding to 8ft board-batten gable ends 10/12 pitch rolled asphalt 12in eaves, south coatroom addition 10x16ft side-gabled east entrance stoop flat bracket roof, NE teacherage 10x12ft side-gable ridge ~6ft lower lap/asphalt siding, east facade two 4/4 windows original section, west three 4/4 windows brick chimney SW roof, south coatroom two four-light windows, plywood-covered openings. Photos PDF 1 page viewed as not-digitized/placeholder in cache check.

## Match decision

Chosen GERS `19e26176-e61e-49b8-959d-a0dfef80ce55` v4, score 25.3, dist 14.7 m,
area 66 m², sources Microsoft ML Buildings. score25.3 dist14.7m nearest, margin25.3, footprint 66m2 11x9m L-ish 7 verts converges original+additions; assumptive nearest<=25m flagged, road match unverified.
Anchor = footprint ring vertex-mean (-107.88191348333334, 40.52748831666667), never the NRHP point
(-107.88175442499994, 40.527383257000054).

## Model / stages / palette / heights

1 original steep gable block + lower teacherage/coatroom ells; 2 east/west 4/4 windows door; 3 stoop, chimney. Palette weathered white lap, dark asphalt.

Heights eave 3.0 m / total 5.6 m: Eave 3.0/total 5.6m 10/12 pitch original; teacherage lower per text.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 13000080 Lay School (moffat, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/2.5/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Text-only: original steep-gable block plus lower ells and stoop present, but 4/4 window rhythm is sparse and chimney/roof intersections are crude.
footprintProblem: none

Assumptive nearest footprint L-ish converges components. Weathered white lap/dark asphalt plausible.
