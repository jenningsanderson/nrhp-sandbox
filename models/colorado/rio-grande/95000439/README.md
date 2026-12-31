---
nrhp_ref: 95000439
name: Carnegie Library
state: colorado
county: rio-grande
city: Monte Vista
address: 120 Jefferson St.
gers_id: a89b9b63-2e7b-4188-bb03-f57518ae0d98
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.1449638875
lat: 37.579923675
eave_height_m: 5.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000439
sculpt: sculpt.py
anchor:
  lon: -106.1449638875
  lat: 37.579923675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000029ce514747895ac010525cfa3cca42405952ee3e47895ac02dc1f39c3eca42407b50ab4349895ac033f4f4b63eca42405d20f76349895ac02bd4e47338ca4240d6b8ed3147895ac066625f5738ca424094f7713447895ac0c6e061da37ca42407e62539d44895ac084f1d3b837ca4240782f528344895ac011244ad63cca424029ce514747895ac010525cfa3cca4240
  bbox:
  - -106.1451044
  - 37.5798255
  - -106.1448067
  - 37.5800389
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000439 — Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Classical Revival one-story raised-basement brick library rectangular 64x30ft hipped asphalt roof wide boxed eaves, red brick beige stringcourses, terra-cotta entry pilasters/entablature stepped cap, exterior brick chimney east, central double doors transom. Photo 1 viewed: brick hip-roof library central entry.

## Match decision

Chosen GERS `a89b9b63-2e7b-4188-bb03-f57518ae0d98` v4, score 90.0, dist 0.0 m,
area 487.9 m², name None, sources ['Microsoft ML Buildings']. point-in score90; Monte Vista Library same footprint rejected there (small stone bldg).
Anchor = footprint ring vertex-mean (-106.1449638875, 37.579923675), never the NRHP point [-106.14509838899994, 37.579932746000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.8×22.8 m block on footprint axes (u at 178.2°,
   front at +v), hip roof, eave 5.0 m / total 7.2 m.
2. Openings/features: 3 front bays, 1 floor(s), features: porch steps chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 95000439 Carnegie Library

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: Footprint is near-square and oversize vs 64x30ft rectangular library, so proportions are wrong; terra-cotta entry pilasters/entablature and central double-door hierarchy replaced by a porch-like canopy.
footprintProblem: footprint 488m2 25.8x22.8m oversize vs text 19.5x9.1m merged/addition
