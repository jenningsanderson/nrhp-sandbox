---
nrhp_ref: '76000391'
name: Dunn House
state: arkansas
county: calhoun
city: Hampton
address: W of Hampton on AR 4
gers_id: f186d271-cc3e-4642-a547-655708da3c58
overture_version: 4
status: finished
held_reason: null
lon: -92.519505225
lat: 33.53609245
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000391
sculpt: sculpt.py
anchor:
  lon: -92.519505225
  lat: 33.53609245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d4ee57013e2157c0c7c90e3b9dc44040ab86b3113e2157c01fc1e84da0c44040027e8d24412157c02598c51fa0c440406286c613412157c0cda0eb0c9dc44040d4ee57013e2157c0c7c90e3b9dc44040
  bbox:
  - -92.519601
  - 33.5360428
  - -92.5194095
  - 33.5361421
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000391 — Dunn House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

1909 one-and-one-half-story L-shaped clapboard Dunn House, medium gable roofs each section, boxed cornice/plain frieze, three chimney stacks, large central front gable dormer imbricated siding/eyebrow window, enclosed east balcony over porch hipped roof brackets/gingerbread, eighteen Doric porch columns curving around SE corner across south/east/part north, double-hung windows, entries with transoms/sidelights, brick-stilt foundation. Section 7 read, photos viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `f186d271-cc3e-4642-a547-655708da3c58` v4, score 90.0, dist 0.0 m,
area 180.7 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, dist 0.0m, area 180.7m2, only candidate; 18.4x12.2m skewed rectangle includes wraparound porch. Identity confident.
Anchor = footprint ring vertex-mean (-92.519505225, 33.53609245), never the NRHP point
(-92.51948499599996, 33.536105715000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -4°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 3.6 m / total 7.4 m from nomination form and photo proportion.
Palette wall [0.88, 0.86, 0.8, 1], roof [0.38, 0.36, 0.34, 1], accent [0.45, 0.4, 0.34, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 76000391 Dunn House (arkansas/calhoun)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/4/4/4 = 3.60
Verdict: PASS
Largest discrepancy: roof is over-complex with intersecting triangular planes versus the documented medium gables and large central front gable dormer
footprintProblem: none

One-and-a-half-storey clapboard L-house with wraparound porch on many columns, three chimneys, dormer/balcony mass and white palette reads clearly against photos; footprint includes porch and fits. Openings are sparse on rear/side elevations and the eyebrow window/gingerbread are not legible, but identity features (porch curve, chimneys, dormer) carry it.

Regression/detail: porch column rhythm regular; added roof complexity without clear evidence is a regression risk; chimneys (3) and dormer present, no invented signage/spire.
