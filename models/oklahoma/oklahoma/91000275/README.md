---
nrhp_ref: '91000275'
name: Edmond Armory
state: oklahoma
county: oklahoma
city: Edmond
address: 431 S. Blvd.
gers_id: fe2881d2-0fb8-498d-aad0-02192b56f717
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.4786073
lat: 35.65003484
eave_height_m: 7
total_height_m: 9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000275
sculpt: sculpt.py
anchor:
  lon: -97.4786073
  lat: 35.65003484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000032d6eda29e5e58c0b86576cc2fd341403e6d9e349e5e58c0e26366553ad34140e72219cda55e58c0d03af4273bd34140102cfd3aa65e58c0a63c049f30d3414032d6eda29e5e58c0b86576cc2fd34140
  bbox:
  - -97.4788959
  - 35.6498962
  - -97.4784061
  - 35.6502428
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000275 — Edmond Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story native sandstone WPA armory 140x125 ft, flat-roof east and barrel-roof west sections in rolled asphalt, recessed panels above east windows, projecting corner pilasters, east central pediment portal with wide piers/medallions, eleven narrow east windows.

## Match decision

Chosen GERS `fe2881d2-0fb8-498d-aad0-02192b56f717` v2, score 104.7, dist 0.0 m,
area 1496.8 m², candidate name 'Edmond History Museum', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.47860730, 35.65003484), never the NRHP point
(-97.47849684299996, 35.65008606500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.3×44.3 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 11 front bays, 9 side bays, 1 floor(s), rect openings, centred entry.
3. Refinement: documented features (portal,sign,flag); sign lettering not modelled.

Heights eave 7 m / total 9 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 91000275 Edmond Armory
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Single-story native sandstone WPA armory 140x125 ft, flat-roof east and barrel-roof west sections in rolled asphalt, recessed panels above east windows, projecting corner pilasters, east central pediment portal with wide piers/medallions, eleven narrow east windows. Model: 1. Massing: footprint-rooted 38.3×44.3 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 11 front bays, 9 side bays, 1 floor(s), rect openings, centred entry. 3. Refinement: documented features (portal,sign,flag); sign lettering not modelled. Match: score 104.7, dist 0.0 m, area 1496.8 m², candidate name 'Edmond History Museum', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.47860730, 35.65003484), never the NRHP point (-97.47849684299996, 35.650086 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Single-story native sandstone WPA armory 140x125 ft, flat-roof east and barrel-roof west sections in rolled asphalt, recessed panels above east windows, projecting corner pilasters, east central pediment portal with wide piers/medallions, eleven narrow east Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: pilaster; unsupported/generic: transom_sill, parapet); triangles 616->630, bbox [47.8, 11.0, 39.1]->[47.8, 11.0, 39.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
