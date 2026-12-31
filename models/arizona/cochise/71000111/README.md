---
nrhp_ref: '71000111'
name: St. Paul's Episcopal Church
state: arizona
county: cochise
city: Tombstone
address: Safford and 3rd Sts.
gers_id: 27948504-8c01-497e-a6fa-ce50f1224a9a
overture_version: 1
status: finished
held_reason: null
lon: -110.06760674
lat: 31.7149802
eave_height_m: 4.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000111
sculpt: sculpt.py
anchor:
  lon: -110.06760674
  lat: 31.7149802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000028e5ff9f54845bc0e8ee84a80cb73f4040f61f3e55845bc04fe042c307b73f4089f60c3c52845bc04011305f03b73f4071e5ec9d51845bc0aea0c44208b73f4028e5ff9f54845bc0e8ee84a80cb73f40
  bbox:
  - -110.0677028
  - 31.7148952
  - -110.0674815
  - 31.7150369
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 71000111 — St. Paul's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Gothic Revival adobe church, rectangular E-W plan, 18in plastered adobe walls, steep saddle/A roof, brick bell tower on north side next to entry (replacing adobe/frame), tall gothic windows, cross finial. Photo 1 viewed.

## Match decision

Chosen GERS `27948504-8c01-497e-a6fa-ce50f1224a9a` v1, score 57.1, dist 7.9 m,
area 169.9 m², name "St. Paul's Episcopal Church", sources ['OpenStreetMap']. Named exact, score 57.1, dist 7.9m, area 169.9m2, margin 37.6.
Anchor = footprint ring vertex-mean (-110.06760674, 31.71498020), never the NRHP point
(-110.06765264299997, 31.715107617000058).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 18.9×9.0 m on footprint axes
   (u at 156.9°, offset (-1.9,0.9) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

Heights eave 4.3 m / total 7.9 m from nomination form and photo proportion.
Wall [0.9, 0.85, 0.76, 1], roof [0.45, 0.4, 0.36, 1], accent [0.55, 0.32, 0.26, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 71000111 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: side gothic windows are sparse (three legible) versus the tall regular rhythm in the photo
footprintProblem: none

## Critique
Steep saddle roof, rectangular adobe nave, brick bell tower at entry corner and cross finial match photo/text; named footprint score 57.1 is convincing. Tower is plain and brick reading depends on texture/palette rather than render colour, openings could be taller/more numerous.

## Regression/detail check
Window shapes are regular gothic, cross finial correct, no invented dormers/chimneys; tower silhouette is present though simplified.
