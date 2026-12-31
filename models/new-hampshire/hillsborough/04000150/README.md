---
nrhp_ref: 1048680
name: Sullivan, Roger, House
state: new-hampshire
county: hillsborough
city: Manshester
address: 168 Walnut St.
gers_id: d642de75-e47d-46cc-90c9-c61d58761af8
overture_version: 2
status: finished
lon: -71.45757010416666
lat: 42.998410129166665
eave_height_m: 7.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000150
sculpt: sculpt.py
anchor:
  lon: -71.45757010416666
  lat: 42.998410129166665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000001bb5673b4bdd51c0e5e088a4cc7f4540693ba6ee4add51c00406a458c97f4540e68d38094add51c0d4af1985c97f4540c82f72054add51c0ecc3d55cc97f4540ed3c3b2a48dd51c0e0151cb9c97f45400b9b012e48dd51c05dc136e2c97f45409acbb2cc47dd51c0bcf781f5c97f4540d57036c247dd51c081b1be81c97f4540291609b746dd51c022d797b6c97f4540171e45e746dd51c0278e97c9cb7f45403537f0b446dd51c02189a8d3cb7f4540a6aa1ace46dd51c068bfa4e7cc7f45406473d53c47dd51c04a4ad5d1cc7f45407cccac4a47dd51c085beaa69cd7f4540e146ca1649dd51c0bbeb110fcd7f4540ec7eba2649dd51c0af0f4647cd7f4540e690d44249dd51c0a9386975cd7f454046de286849dd51c0026ac592cd7f45408de9ae9149dd51c067a5ff9bcd7f45400a95c9ba49dd51c0d8ea1791cd7f45404b8457dc49dd51c014799274cd7f45401c17c4f649dd51c097cd774bcd7f4540284fb4064add51c020274c18cd7f4540da6c510b4add51c02c0318e0cc7f45401bb5673b4bdd51c0e5e088a4cc7f4540
  bbox:
  - -71.4577168
  - 42.9983321
  - -71.4574406
  - 42.9984622
publishable: true
held_reason: null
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

# 04000150 — Sullivan, Roger, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1892 2.5-story Queen Anne, east facade to Walnut St, steeply hipped slate roof with cross gables and 3-story circular north tower with conical roof/finial, clapboard + patterned shingle walls with belt courses, full east porch with pediments/square posts on shingled bases, 2-story 3-sided south-east bay, varied 1/1 + stained glass, exterior brick chimney north. Photo 1 viewed (south/east). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 7.5 m / total 13.0 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `d642de75-e47d-46cc-90c9-c61d58761af8` v2, score 38.8, dist 1.2 m,
area 254.0 m², sources OpenStreetMap, Microsoft ML Buildings. confident: score 38.8, 1.2m, 254m2 with north tower notch in outline; second candidate 114.4m2 south at 6.2m is carriage house, rejected for main house. City spelled Manshester in source props, Manchester in nomination.
Anchor = footprint ring vertex-mean (-71.4575701, 42.9984101), never the NRHP point
(-71.45771751299998, 42.998352770000054).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 7.5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.
5. Stage-5 fix (judge HELD 3.20): east and south cross gables built through the steep hip (dormers removed), porch pediment with disc over the east entrance, two-story three-sided SE bay replacing the flat rectangle, patterned-shingle course, tower finial. Regression/detail check: render viewed, bay/porch windows regular, conical tower silhouette retained. Awaiting re-judge.

## Judge reviews

# Judge review — 04000150 Sullivan, Roger, House
Judge agent: separate judge
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Add the documented cross gables to the steeply hipped slate roof (dormers are not a substitute) and porch pediments.
footprintProblem: none
Circular north tower with conical roof and hipped main roof read correctly, but roof silhouette lacks cross gables and the SE bay is a flat-topped rectangle, not 2-story 3-sided.
East porch door/windows and side rhythm are regular, yet uniformly repeated on every elevation; varied 1/1 and stained glass not captured.
Full east porch with columns/rail, dormers and chimney present; pediments, patterned-shingle differentiation and finial detail missing/weak.
Cream clapboard texture and dark slate roof plausible; belt courses only as trim bands, chimney accent brown not brick/terra-cotta.
Confident match with tower notch; carriage house correctly excluded, footprintProblem none.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Varied 1/1 and stained-glass openings and belt-course/patterned-shingle differentiation remain generic; refine from photo 1 if iterating further.
footprintProblem: none
Improvement vs prior 3.20: east and south cross gables now cut through the steep hip (dormers removed, not substituted), porch pediment with disc, two-story three-sided SE bay, patterned-shingle course and tower finial added.
Regression check vs stage 3: bay/porch windows regular, conical north-tower silhouette retained and sharpened by the finial, no complexity without evidence.
Passes the bar (mean >=3.5, none <3, footprint >=3); confident tower-notch match, carriage house correctly excluded.
