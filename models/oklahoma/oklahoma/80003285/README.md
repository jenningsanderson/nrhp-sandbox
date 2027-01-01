---
nrhp_ref: '80003285'
name: Harbour-Longmire Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 420 W. Main St.
gers_id: daf00d85-c8db-4942-b410-fc53b8c11769
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52004364
lat: 35.46749634
eave_height_m: 32
total_height_m: 33
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003285
sculpt: sculpt.py
anchor:
  lon: -97.52004364
  lat: 35.46749634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003e5a9c314c6158c04e74a785dcbb4140cc2555db4d6158c0832b4597dcbb4140672f36084e6158c05ea2d524d3bb41409dbb5d2f4d6158c07ce99216d3bb4140aff83c354d6158c05947fa59d1bb414031e24c5d436158c0ee4e88cad0bb414061808ea0426158c060c2b2e3d0bb4140c071be7d426158c051d43ec2d5bb414067406260426158c0d78bfc55dbbb41404f88cad0426158c0f5e62620dcbb41403e5a9c314c6158c04e74a785dcbb4140
  bbox:
  - -97.5203877
  - 35.4673093
  - -97.5196763
  - 35.4676694
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003285 — Harbour-Longmire Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nine-story dark-red brick/limestone Gothic, 75x140 ft, north face; ground plate glass, ornate metal canopies, clerestory intersecting collegiate arches in Bedford limestone to third floor, brick floors 4-7 vertically aligned windows, eighth ornamental limestone arched windows, ninth blue/orange tile addition; plain other faces, rooftop HARBOUR-LONGMIRE sign in photo.

## Match decision

Chosen GERS `daf00d85-c8db-4942-b410-fc53b8c11769` v4, score 90.0, dist 0.0 m,
area 2385.7 m², candidate name None, sources ['OpenStreetMap'].
Footprint 64 m wide vs 75 ft (23 m) documented width: merged; modelled documented-width western portion only.
Anchor = footprint ring vertex-mean (-97.52004364, 35.46749634), never the NRHP point
(-97.52034796699996, 35.467591294000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×39.8 m block (u at 0°, front at +v), roof form per nomination/photo.
2. Openings/features: 6 front bays, 8 side bays, 9 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,canopy,sign,topband); sign lettering not modelled.

Heights eave 32 m / total 33 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): ribbon/clerestory glazing band across front; documented arched openings aligned on the front face; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003285 Harbour-Longmire Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Nine-story dark-red brick/limestone Gothic, 75x140 ft, north face; ground plate glass, ornate metal canopies, clerestory intersecting collegiate arches in Bedford limestone to third floor, brick floors 4-7 vertically aligned windows, eighth ornamental limestone arched windows, ninth blue/orange tile addition; plain other faces, rooftop HARBOUR-LONGMIRE sign in photo. Model: 1. Massing: footprint-rooted 24.5×39.8 m block (u at 0°, front at +v), roof form per nomination/photo. 2. Openings/features: 6 front bays, 8 side bays, 9 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,canopy,sign,topband); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 2385.7 m², candidate name None, sources ['OpenStreetMap']. Footprint 64 m wide vs 75 ft (23 m) documented width: merged; modelled documented-width western portion only. Anchor = footprint ring vertex-mean (-97.52004364, 35.46749634), never the NRHP point (-97.52034796699 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (16 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Nine-story dark-red brick/limestone Gothic, 75x140 ft, north face; ground plate glass, ornate metal canopies, clerestory intersecting collegiate arches in Bedford limestone to third floor, brick floors 4-7 vertically aligned windows, eighth ornamental limestone arched windows, ninth blue/orange tile addition; plain Stage-5 fix components: ribbon, arches, sign, reveals (evidence-supported: ribbon, arches, sign, reveals; unsupported/generic: none); triangles 3848->3950, bbox [24.6, 33.3, 41.0]->[24.6, 33.3, 41.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
