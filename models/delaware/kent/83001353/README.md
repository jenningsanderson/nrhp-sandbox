---
nrhp_ref: '83001353'
name: McClary House
state: delaware
county: kent
city: Leipsic
address: Main and McClary Sts.
gers_id: c078ee95-6151-4161-84f7-815bdb906e54
overture_version: 2
status: held
lon: -75.51377146
lat: 39.23991724
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001353
anchor:
  lon: -75.51377146
  lat: 39.23991724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000567daeb6e2e052c0558a7846b69e4340dfed8b95e2e052c0cd508138b49e4340e7b63302e0e052c0689f7d9bb49e43405e465623e0e052c0f0d874a9b69e4340567daeb6e2e052c0558a7846b69e4340
  bbox:
  - -75.5138375
  - 39.2398749
  - -75.5136724
  - 39.2399494
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 749825ef-c987-4d77-a77d-c163a3a2b46b
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001353 — McClary House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1598: NE corner Main/McClary, parcel fronting Main 39 ft wide 136 ft deep; "timber framed, two-story, single-pile dwelling" weatherboard, brick foundation, hall-parlor, interior gable-end chimney either end, common-rafter roof wood shingles under tin, asbestos siding, wings on rear elevation, central door flanked by windows, cornice partial return. Photo p.1: 3-bay facade with dark shutters behind full screened porch, tin roof, both end chimneys, side door on gable end, rear wings beyond.

MATCH: REASSIGNED: top candidate unnamed 102.8 m2 at dist 0.3 m, 31 m east in rear of parcel - rejected as rear-lot building, not the Main-St-fronting house. Chosen 2nd candidate exact name "McClary House", score 33.7, dist 31.3 m, area 95.2 m2, rectangle 13.6x7.0 m at Main St edge = facade width + single-pile depth + rear wings, matching 39-ft frontage parcel.

Identity confidence: medium-high after reassignment (exact name + Main St frontage; NRHP point sits on rejected rear building). Chosen GERS c078ee95-6151-4161-84f7-815bdb906e54 v2,
score 33.7, dist 31.3 m, area 95.2 m2,
Overture height 3.9948394298553467, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'McClary House',
evidence ["name-sim 1.00 'McClary House'"]. NRHP point [-75.51331189099994, 39.239865128000076] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51377146, 39.23991724), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands,
   cornices/chimneys/porches as documented.

Heights: eave 5.6 m, total 9.0 m. Eave 5.6/ridge 8.4 m, chimneys 9.0 m from Photo p.1; Overture height 3.99 m is not total, unused.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Footprint problem: rectangle merges main+porch+rear wings; splits inferred; rear wing modelled narrower than footprint.

## Stage 5 fix (KF12)
Added full-height dark screen panels between porch posts across front and both returns (photo p.1), replacing open rail-only porch; screen-door panel included in regular panel rhythm. Related: brick foundation plinth darkened/tightened, rear wing lowered (eave 3.2->2.7 m, ridge 5.1->4.0 m) toward low rear wings in photo. Regression: 3-bay facade/shutters/chimneys unchanged, openings regular. Rendered candidate (both azimuths; screened porch clear in flip view) and viewed; candidate == rounds/stage-5.gltf.

## Judge reviews

# Judge — 83001353 McClary House (separate critical judge KJ11, did not sculpt)
Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Full-width screened porch that dominates the photographed facade is modelled only as columns, rail and shed roof with no screen panels, so the facade reads open rather than screened.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Evidence: README+sculpt.py, cache-K7 nomination Text K-1598 + Photo p.1, fresh render of candidate.gltf via pipeline/render_gltf_png.py.
Justification: Massing/roof 3.5 — two-story single-pile gabled main block with both interior end chimneys, front porch and rear wings is the right composition, but the main roof is steep/tall and the single rear wing is larger and taller than the low rear wings in the photo. Openings/bays 3.5 — three-bay facade with central door flanked by windows, three shuttered upper windows and gable-end side door match the photo and stay regular; rear/side counts are inferred. Features 3.0 — porch columns/rail, upper shutters, cornice band and chimneys present; screen panels, partial cornice return as such, and brick foundation are absent/simplified. Materials/color 3.5 — pale shingle/weatherboard walls, dark tin roof and dark shutters match the photo; foundation plinth is pale trim, not brick. Footprint fit 3.0 — 13.6x7.0 m rectangle merges main block, porch and rear wings, with splits inferred and the rear wing modelled narrower than the outline. Regularity/regression: bay rhythm regular, no irregular overlap; silhouette is correct in kind.
Identity: medium-high after reassignment — chosen footprint is exact-named 'McClary House' at the Main St. edge matching the 39-ft frontage parcel, rejecting the nearer unnamed rear-lot building on which the NRHP point sits; anchor unverified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Merged 13.6x7.0 m rectangle still forces inferred main/porch/rear splits, with a single modelled rear wing narrower than the outline versus the low plural rear wings in the photo.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf and rendered fresh; compared with cache-K7 nomination text K-1598/photo p.1 and stage-3 render. Stage-5 fix addressed the prior largest discrepancy: full-height dark screen panels now span porch front and both returns in a regular panel rhythm including screen-door panel, replacing the open rail-only porch; foundation plinth darkened and rear wing lowered (ridge 4.0 m) toward photo. Massing 3.5 (2-story single-pile gabled block, both end chimneys; main roof still steep/tall), openings 3.5 (regular 3-bay facade, shuttered upper windows, gable-end side door), features 3.5, materials 3.5 (pale walls, dark tin roof/shutters; plinth dark rather than brick), footprint 3.0. Regression: no irregular openings or unevidenced complexity; silhouette correct in kind. Identity: medium-high after reassignment (exact-named footprint at Main St edge matching 39-ft frontage; nearer rear-lot building rejected, anchor unverified).
