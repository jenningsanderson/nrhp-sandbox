---
nrhp_ref: '82001662'
name: Clark Memorial Clubhouse
state: arizona
county: yavapai
city: Clarkdale
address: Off N. 9th St.
gers_id: a1d2c1bf-88d4-49ed-af07-bb932243af43
overture_version: 2
status: finished
held_reason: null
lon: -112.05634274
lat: 34.77216609
eave_height_m: 7.5
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001662
sculpt: sculpt.py
anchor:
  lon: -112.05634274
  lat: 34.77216609
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000ea549ee59e035cc0e3056c62dc624140cc3857de9f035cc0c5628a28dc624140148c94779f035cc0a4fa7376d7624140d388997d9e035cc0c19d55b0d7624140af0edb719e035cc0d322ec25d762414028092efb9a035cc0afbc9af2d762414040c1c58a9a035cc03bccf2d0d262414075bae2989b035cc0356bdf92d262414039b93a5b9b035cc00d54c6bfcf6241408d5e0d509a035cc07ef502fdcf624140a544b7039a035cc0d375977acc6241404d8f5ced97035cc04a78e7f5cc62414094c8f43a98035cc05a338d81d0624140832ff1ec97035cc08fea2a93d0624140be30992a98035cc0b8014466d3624140472bad7598035cc0170a7d55d3624140296e26f098035cc044bef0efd862414083740c2398035cc06766c11fd96241403b21cf8998035cc089ced7d1dd6241401c61acca99035cc05ff30588dd624140175cbdd499035cc0ee3724ffdd6241404f90d8ee9e035cc0368efdd1dc624140ea549ee59e035cc0e3056c62dc624140
  bbox:
  - -112.0566326
  - 34.7718652
  - -112.0561478
  - 34.7723998
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001662 — Clark Memorial Clubhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence (Section 7 read; Photos PDF viewed)

1926 Spanish Colonial Revival/Neo-Classical clubhouse, buff stucco, Spanish tile hipped/shed roofs, 3 elements: north Gymnasium/Auditorium 133x62ft 1.5-story with recessed 3-arch arcade, flankers with round windows/balconets, 6 pilaster bays N/S; lower connector; south Men's Lounge with 3x1-bay hipped portico on 4 piers + 3 round arches. West elevation panorama viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `a1d2c1bf-88d4-49ed-af07-bb932243af43` v2, score 115.0, dist 0.0 m,
area 1293.0 m², sources OpenStreetMap, Microsoft ML Buildings. score115 point-in + name-sim1.00, 1293m2 complex plan.
Identity: identity confident: point-in-footprint + exact name.
Anchor = footprint ring vertex-mean (-112.05634274, 34.77216609), never the NRHP point [-112.05636361799998, 34.77229220800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 7.9°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.85, 0.76, 0.62, 1] / roof [0.6, 0.3, 0.2, 1] / accent [0.3, 0.26, 0.22, 1], texture stucco, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 7.5 m / total 9.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Independent judge — 82001662 Clark Memorial Clubhouse

Scores: 3.5/3/3/3.5/4.5 = 3.50
Verdict: PASS
Largest discrepancy: gymnasium arcade/flanker round windows and balconets are simplified, and pilaster bays read as protruding trim boxes
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Three-element composition (north gymnasium/auditorium, lower connector, south lounge), Spanish-tile hipped roofs, buff stucco, 3-arch arcade, lounge portico on piers with 3 arches, and 6-bay pilaster rhythm are all present and footprint is point-in/name-exact (1293 m2). Openings are regular; round windows are arched rather than round and balconet rails are minimal.

Regression/detail check: Stage1->3 adds arches/bays/rails without irregular openings. Silhouette roofs/arcade correct in kind; refine round-window/balconet detail only.
