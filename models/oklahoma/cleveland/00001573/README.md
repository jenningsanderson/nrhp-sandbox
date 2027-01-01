---
nrhp_ref: '00001573'
name: United States Post Office--Norman
state: oklahoma
county: cleveland
city: Norman
address: 207 E. Gray St.
gers_id: 7c9e1109-ac73-46f6-ad1a-4d412d859c6a
overture_version: 2
status: finished
held_reason: null
lon: -97.44235426
lat: 35.22285621
eave_height_m: 5.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001573
sculpt: sculpt.py
anchor:
  lon: -97.44235426
  lat: 35.22285621
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d2f995734e5c58c07722d2808b9c4140f9dc64af525c58c07976f9d6879c4140f47eedaa515c58c015472fb4849c41408ffbfb31525c58c04541953f849c4140cb5e002b515c58c011966714819c41400f4cc9cd4b5c58c0e50412b9859c4140912749d74c5c58c0556ccceb889c4140553a0e724d5c58c0e46e6b66889c4140d2f995734e5c58c07722d2808b9c4140
  bbox:
  - -97.4425467
  - 35.2226892
  - -97.4421267
  - 35.2230073
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 00001573 — United States Post Office--Norman

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Norman US Post Office 1932: one-story blond brick limestone foundation/ornament, terra-cotta cornice, hipped front (tile originally, asphalt now) + flat rear, Palladian arched windows fanlights, bronze double door green marble columns, terra-cotta eagle over entry, chimney/roof vents. Photos viewed.

## Match decision

Chosen GERS `7c9e1109-ac73-46f6-ad1a-4d412d859c6a` v2, score 90.0, dist 0.0 m,
area 726.2 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 86.7, 726m2, current name NPS Professional Development Center. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44235426, 35.22285621), never the NRHP point
(-97.44234308799997, 35.222821914000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.7×24.1 m frame on footprint axes (u at 27.7°),
   roof/tower massing per nomination (hip).
2. Openings/features: 5-bay front / 5-bay sides, 1 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 5.6 m / total 7.8 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 00001573 United States Post Office--Norman
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Norman US Post Office 1932: one-story blond brick limestone foundation/ornament, terra-cotta cornice, hipped front (tile originally, asphalt now) + flat rear, Palladian arched windows fanlights, bronze double door green marble columns, terra-cotta eagle over entry, chimney/roof vents. Photos viewed. Model: 1. Massing: footprint-rooted 33.7×24.1 m frame on footprint axes (u at 27.7°), roof/tower massing per nomination (hip). 2. Openings/features: 5-bay front / 5-bay sides, 1 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docu Match: score 90.0, dist 0.0 m, area 726.2 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 86.7, 726m2, current name NPS Professional Development Center. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44235426, 35.22285621), never the NRHP point (-97.4423430 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
