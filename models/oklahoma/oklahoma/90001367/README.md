---
nrhp_ref: '90001367'
name: Buttram, Frank and Merle, House and Grounds
state: oklahoma
county: oklahoma
city: Nichols Hills
address: 7316 Nichols Rd.
gers_id: b0ba1d5a-7a2f-46ee-a479-c9674c3fed37
overture_version: 2
status: finished
held_reason: null
lon: -97.53327472
lat: 35.55739961
eave_height_m: 10
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001367
sculpt: sculpt.py
anchor:
  lon: -97.53327472
  lat: 35.55739961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006da6e7821f6258c01b8a969757c7414031ea5a7b1f6258c0bf3225485bc74140e94bca38216258c0b92d36525bc74140548cf337216258c019c0a5ad5bc741406b836e8a226258c0bfbc5bb45bc741403cffd192226258c05646239f57c7414060d85020226258c098079f9c57c741408957fe21226258c0ebf18cc756c741407e22aa4b216258c003345bc356c7414054a3fc49216258c080c5d0a057c741406da6e7821f6258c01b8a969757c74140
  bbox:
  - -97.5333602
  - 35.5573353
  - -97.5331715
  - 35.5574861
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001367 — Buttram, Frank and Merle, House and Grounds

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Beaux-Arts Buttram mansion 1938, full basement, attached five-car garage/servants via arched walkway, loose H plan, red ceramic barrel-tile roof over generous modillion cornice, five chimneys, north U-drive under porte-cochere, formal grounds/fountains.

## Match decision

Chosen GERS `b0ba1d5a-7a2f-46ee-a479-c9674c3fed37` v2, score 22.4, dist 17.6 m,
area 233.4 m², candidate name None, sources ['Esri Community Maps', 'Microsoft ML Buildings'].
Tiny garden footprints at point rejected; three adjacent north footprints are split H wings, centre chosen as primary, all in FOOTPRINTS.
Anchor = footprint ring vertex-mean (-97.53327472, 35.55739961), never the NRHP point
(-97.53322274799996, 35.55718361300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 53.0×16.7 m block (u at 0°, front at +v), roof form per nomination/photo.
2. Openings/features: 9 front bays, 6 side bays, 2 floor(s), arch openings, centred entry.
3. Refinement: documented features (hshape,chimneys,porch); sign lettering not modelled.

Heights eave 10 m / total 13.2 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): service/garage bay door with header on front; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 90001367 Buttram, Frank and Merle, House and Grounds
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story Beaux-Arts Buttram mansion 1938, full basement, attached five-car garage/servants via arched walkway, loose H plan, red ceramic barrel-tile roof over generous modillion cornice, five chimneys, north U-drive under porte-cochere, formal grounds/fountains. Model: 1. Massing: footprint-rooted 53.0×16.7 m block (u at 0°, front at +v), roof form per nomination/photo. 2. Openings/features: 9 front bays, 6 side bays, 2 floor(s), arch openings, centred entry. 3. Refinement: documented features (hshape,chimneys,porch); sign lettering not modelled. Match: score 22.4, dist 17.6 m, area 233.4 m², candidate name None, sources ['Esri Community Maps', 'Microsoft ML Buildings']. Tiny garden footprints at point rejected; three adjacent north footprints are split H wings, centre chosen as primary, all in FOOTPRINTS. Anchor = footprint ring vertex-mean (-97.5 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/4/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story Beaux-Arts Buttram mansion 1938, full basement, attached five-car garage/servants via arched walkway, loose H plan, red ceramic barrel-tile roof over generous modillion cornice, five chimneys, north U-drive under porte-cochere, formal Stage-5 fix components: service, arches (evidence-supported: service, arches; unsupported/generic: none); triangles 2024->2132, bbox [53.6, 13.9, 19.0]->[53.6, 13.9, 19.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
