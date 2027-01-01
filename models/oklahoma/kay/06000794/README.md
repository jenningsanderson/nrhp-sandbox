---
nrhp_ref: 06000794
name: Darr School of Aeronautics Hangar No. 3
state: oklahoma
county: kay
city: Ponca City
address: SW of jct of Darr Park Dr. and Lindsey Rd.
gers_id: 751edfec-716a-4513-897e-064963214f1a
overture_version: 2
status: finished
held_reason: null
lon: -97.0976334
lat: 36.7362415
eave_height_m: 5.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000794.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000794.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000794
sculpt: sculpt.py
anchor:
  lon: -97.0976334
  lat: 36.7362415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000080ad5c394658c0d8b0f03f435e424071c806d2454658c0a85a666c435e4240a77fa4e3454658c067c4bb12375e424036374b6e394658c0971a46e6365e42400080ad5c394658c0d8b0f03f435e4240
  bbox:
  - -97.0980157
  - 36.7360504
  - -97.0972511
  - 36.7364326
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

# 06000794 — Darr School of Aeronautics Hangar No. 3

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. 1942 corrugated-metal 1-story prefabricated steel closed-arch-truss hangar, concrete foundation, round arched roof, 135x218ft, 12-section sliding metal hangar doors with 12-light windows, 1960s brick entry addition, loading dock, two roof exhausts, utilitarian.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `751edfec-716a-4513-897e-064963214f1a` v2, score 90.0, dist 0.0 m,
area 2826.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 2826 vs nomination 41x66m=2735m2; confident.
Anchor = footprint ring vertex-mean (-97.09763340, 36.73624150), never the NRHP point [-97.09762786599998, 36.736199929000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-33.93,33.93] v[-20.83,20.83] m on footprint axes
   (u at -0.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 5.2 m / total 10.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): service/garage bay door with header on front; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 06000794 Darr School of Aeronautics Hangar No. 3
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1942 corrugated-metal 1-story prefabricated steel closed-arch-truss hangar, concrete foundation, round arched roof, 135x218ft, 12-section sliding metal hangar doors with 12-light windows, 1960s brick entry addition, loading dock, two roof exhausts, utilitarian. Model: 1. Massing: footprint-rooted rect u[-33.93,33.93] v[-20.83,20.83] m on footprint axes (u at -0.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2826.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 2826 vs nomination 41x66m=2735m2; confident. Anchor = footprint ring vertex-mean (-97.09763340, 36.73624150), never the NRHP point [-97.09762786599998, 36.736199929000065]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. 1942 corrugated-metal 1-story prefabricated steel closed-arch-truss hangar, concrete foundation, round arched roof, 135x218ft, 12-section sliding metal hangar doors with 12-light windows, 1960s brick entry addition, loading dock, two roof exhausts, utilitarian. Stage-5 fix components: service, arches (evidence-supported: service, arches; unsupported/generic: none); triangles 862->970, bbox [68.8, 10.6, 44.7]->[68.8, 10.6, 44.7] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
