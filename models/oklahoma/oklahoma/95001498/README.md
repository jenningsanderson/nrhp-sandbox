---
nrhp_ref: '95001498'
name: Elks Victory Lodge--Ruby's Grill Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 322 NE 2nd
gers_id: 9caa35c3-0aa6-4c9e-9357-9e729a6b69dd
overture_version: 2
status: finished
held_reason: null
lon: -97.5064385
lat: 35.46934928
eave_height_m: 8
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001498
sculpt: sculpt.py
anchor:
  lon: -97.5064385
  lat: 35.46934928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000029c9df626a6058c0e01fa5c810bc4140f48d4358686058c021b30ea210bc4140e8274124686058c08f50d8ea17bc41401d63dd2e6a6058c04dbd6e1118bc414029c9df626a6058c0e01fa5c810bc4140
  bbox:
  - -97.5064933
  - 35.4692576
  - -97.5063563
  - 35.4694845
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 95001498 — Elks Victory Lodge--Ruby's Grill Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick Commercial Style 1929, 35 ft facade x c.100 ft, two storefronts, metal casement row above, empty nameplate in stepped parapet, red brick with buff-brick pattern outlining parapet/pilasters/kickplates/beltcourse; side few windows. Photo also shows later one-story side addition not modelled as main.

## Match decision

Chosen GERS `9caa35c3-0aa6-4c9e-9357-9e729a6b69dd` v2, score 38.9, dist 1.1 m,
area 278.2 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.50643850, 35.46934928), never the NRHP point
(-97.50648205999994, 35.46949430400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.4×25.1 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 4 front bays, 9 side bays, 2 floor(s), rect openings, centred entry.
3. Refinement: documented features (stepped,signband); sign lettering not modelled.

Heights eave 8 m / total 8.9 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 95001498 Elks Victory Lodge--Ruby's Grill Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story brick Commercial Style 1929, 35 ft facade x c.100 ft, two storefronts, metal casement row above, empty nameplate in stepped parapet, red brick with buff-brick pattern outlining parapet/pilasters/kickplates/beltcourse; side few windows. Photo also shows later one-story side addition not modelled as main. Model: 1. Massing: footprint-rooted 12.4×25.1 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 4 front bays, 9 side bays, 2 floor(s), rect openings, centred entry. 3. Refinement: documented features (stepped,signband); sign lettering not modelled. Match: score 38.9, dist 1.1 m, area 278.2 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.50643850, 35.46934928), never the NRHP point (-97.50648205999994, 35.46949430400008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
