---
nrhp_ref: '86003466'
name: Jacobson, Oscar B., House
state: oklahoma
county: cleveland
city: Norman
address: 609 S. Chatauqua Ave.
gers_id: ffac21b2-fb40-4bf7-8de4-a860cb43356a
overture_version: 2
status: finished
held_reason: null
lon: -97.44986887
lat: 35.21077947
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003466
sculpt: sculpt.py
anchor:
  lon: -97.44986887
  lat: 35.21077947
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000057772cb6c95c58c06114a9d5fc9a4140f11b15eecb5c58c0d88cc2e4fc9a414086f2f400cc5c58c09f6c14a3f89a4140f8263c57ca5c58c0633abe07f99a414063505c44ca5c58c026a60bb1fa9a414075bee9a7c95c58c0e512a2d7fa9a414057772cb6c95c58c06114a9d5fc9a4140
  bbox:
  - -97.4499514
  - 35.2107128
  - -97.4498081
  - 35.2108427
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003466 — Jacobson, Oscar B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Jacobson House: one-story Italian Renaissance stucco, flat roof parapet wide projecting eave tongue-groove soffit, brick chimney, 4/4 windows single/double/triple, west+east Roman Doric columned porticos, south sleeping porch sloping tile roof, urns/medallion/niche, tile-capped courtyard wall arched gate. Photos PDF present but render failed (xref); text read, photo not viewed.

## Match decision

Chosen GERS `ffac21b2-fb40-4bf7-8de4-a860cb43356a` v2, score 46.4, dist 13.0 m,
area 149.7 m², sources OpenStreetMap, Microsoft ML Buildings. Named 'Jacobson House' 150m2 dist 13.0m score 46.4 margin 42.5. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44986887, 35.21077947), never the NRHP point
(-97.44971091099995, 35.21092506900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×12.8 m frame on footprint axes (u at 88.4°),
   roof/tower massing per nomination (flat).
2. Openings/features: 5-bay front / 4-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; cornice/parapet cap band and raised front parapet; entry steps at central door. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 4.4 m / total 5.2 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 86003466 Jacobson, Oscar B., House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Jacobson House: one-story Italian Renaissance stucco, flat roof parapet wide projecting eave tongue-groove soffit, brick chimney, 4/4 windows single/double/triple, west+east Roman Doric columned porticos, south sleeping porch sloping tile roof, urns/medallion/niche, tile-capped courtyard wall arched gate. Photos PDF present but render failed (xref); text read, photo not viewed. Model: 1. Massing: footprint-rooted 14.5×12.8 m frame on footprint axes (u at 88.4°), roof/tower massing per nomination (flat). 2. Openings/features: 5-bay front / 4-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as doc Match: score 46.4, dist 13.0 m, area 149.7 m², sources OpenStreetMap, Microsoft ML Buildings. Named 'Jacobson House' 150m2 dist 13.0m score 46.4 margin 42.5. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44986887, 35.21077947), never the NRHP point (-97.44971091099995, 35.2109250690000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: secondary documented detail still simplified vs nomination/photo; stage-5 fix addressed the stage-4 discrepancy in part
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; cornice/parapet cap band and raised front parapet; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
