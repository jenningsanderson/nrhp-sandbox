---
nrhp_ref: '82001494'
name: Mahoney-Clark House
state: oklahoma
county: comanche
city: Lawton
address: 513-515 W. Gore Ave.
gers_id: 6127b483-6794-4c48-8642-b7ec5c3ff198
overture_version: 4
status: finished
held_reason: null
lon: -98.396481925
lat: 34.60943961666667
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001494
sculpt: sculpt.py
anchor:
  lon: -98.396481925
  lat: 34.60943961666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009aa95a1c5f9958c046bafa0c034e4140e71890bd5e9958c0b7ff1202034e4140118134ad5e9958c051bea085044e414022872de2609958c0819e61c5044e4140044070f0609958c0db03087a034e41407554da87619958c07bfbce8a034e4140b02770a1619958c0f96aa22a014e414034c40ce8609958c071b5a915014e4140fe3a81fa609958c00c52955bff4d41406a566c825e9958c00cf67013ff4d41404de19c6c5e9958c029ef3e22014e4140c33f11305f9958c047640e38014e41409aa95a1c5f9958c046bafa0c034e4140
  bbox:
  - -98.3965839
  - 34.6093468
  - -98.3963882
  - 34.6095206
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 82001494 — Mahoney-Clark House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mahoney-Clark House 1909 up-and-down duplex, buff brick Spanish Colonial/Mediterranean, curvilinear gables with corbelled shoulders capped stone finials, Ohio stone gable parapet caps/towering chimney/window sills, decorative lintels and crowning window with iron grille on south front gable, turned-wood balustrade front porch, three-sided bay second floor, attic+basement. Section 7 read; Photos viewed.

## Match decision

score 90 point-in-footprint, margin 68.5; 250.8m2; identity confident.
Chosen GERS `6127b483-6794-4c48-8642-b7ec5c3ff198` v4, score 90.0, dist 0.0 m,
area 250.8 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.396481925, 34.60943961666667), never the NRHP point [-98.39644307599997, 34.609413301000075].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 17.9×18.26 m on footprint axes (u at -3.9°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.

Heights eave 7.2 m / total 9.8 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 82001494 Mahoney-Clark House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: curvilinear gable approximated stepped parapet+finials
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mahoney-Clark House 1909 up-and-down duplex, buff brick Spanish Colonial/Mediterranean, curvilinear gables with corbelled shoulders capped stone finials, Ohio stone gable parapet caps/towering chimney/window sills, decorative lintels and crowning window with iron grille on south front gable, turned-wood balustrade front porch, three-sided bay second floor, attic+basement. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 17.9×18.26 m on footprint axes (u at -3.9°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering  Match: score 90 point-in-footprint, margin 68.5; 250.8m2; identity confident. score 90.0, dist 0.0 m, area 250.8 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-98.396481925, 34.60943961666667), never the NRHP point [-98.3964430759 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
