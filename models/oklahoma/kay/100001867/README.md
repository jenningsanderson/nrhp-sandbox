---
nrhp_ref: '100001867'
name: McGraw, James J., House
state: oklahoma
county: kay
city: Ponca City
address: 400 N. 4th St.
gers_id: b59f6c92-a3d5-4999-b8bd-d4a4facbbec0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.08010744
lat: 36.70698993
eave_height_m: 8.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001867
sculpt: sculpt.py
anchor:
  lon: -97.08010744
  lat: 36.70698993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a8d5a1e41f4558c0cfe858ef815a42409093d3e81f4558c06b6b9fe9805a42406b9a779c224558c0055e7704815a4240ad72fcab224558c09c1551137d5a42407ef49727214558c0259d37047d5a424066b2c92b214558c055df54ff7b5a4240497144ad1f4558c0de663bf07b5a42400294d0a71f4558c0de32f1587d5a4240917f66101f4558c037363b527d5a42405bc8c8fe1e4558c06aad1ee6815a4240a8d5a1e41f4558c0cfe858ef815a4240
  bbox:
  - -97.0802412
  - 36.7069073
  - -97.0800168
  - 36.7070903
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001867 — McGraw, James J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2.5-story red brick Prairie School house, clay tile hipped roof front/side dormers, 1-story porte-cochere north, 2-story brick/stucco sunroom south, shed front porch wood columns/brick kneewall, exaggerated piers, brackets deep eaves, brick chimneys, 4-bay east front centered entry, 1/1 + diamond-muntin windows.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `b59f6c92-a3d5-4999-b8bd-d4a4facbbec0` v4, score 36.5, dist 3.5 m,
area 301.7 m², sources ['Microsoft ML Buildings']. score 36.5 dist 3.5 area 302, margin 3.9 over 165m2 neighbour; house+porch scale convergence.
Anchor = footprint ring vertex-mean (-97.08010744, 36.70698993), never the NRHP point [-97.08014999999995, 36.707092000000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9.03,11.17] v[-7.82,11.81] m on footprint axes
   (u at 88.6°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 8.5 m / total 11.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100001867 McGraw, James J., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2.5-story red brick Prairie School house, clay tile hipped roof front/side dormers, 1-story porte-cochere north, 2-story brick/stucco sunroom south, shed front porch wood columns/brick kneewall, exaggerated piers, brackets deep eaves, brick chimneys, 4-bay east front centered entry, 1/1 + diamond-muntin windows. Model: 1. Massing: footprint-rooted rect u[-9.03,11.17] v[-7.82,11.81] m on footprint axes (u at 88.6°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 36.5, dist 3.5 m, area 301.7 m², sources ['Microsoft ML Buildings']. score 36.5 dist 3.5 area 302, margin 3.9 over 165m2 neighbour; house+porch scale convergence. Anchor = footprint ring vertex-mean (-97.08010744, 36.70698993), never the NRHP point [-97.08014999999995, 36.707092000000046]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2.5-story red brick Prairie School house, clay tile hipped roof front/side dormers, 1-story porte-cochere north, 2-story brick/stucco sunroom south, shed front porch wood columns/brick kneewall, exaggerated piers, brackets deep eaves, brick Stage-5 fix components: porch_gable, cornice_dentil, arches, dormer (evidence-supported: porch_gable, cornice_dentil, arches, dormer; unsupported/generic: none); triangles 596->862, bbox [20.1, 12.0, 20.5]->[22.2, 12.0, 20.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
