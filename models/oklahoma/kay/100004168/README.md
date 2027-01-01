---
nrhp_ref: '100004168'
name: Marland, Charlotte, House
state: oklahoma
county: kay
city: Ponca City
address: 919 E. Grand Ave.
gers_id: 9b6ffb05-e091-46ae-bc3f-9798c985d726
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.07247818
lat: 36.70384065
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004168
sculpt: sculpt.py
anchor:
  lon: -97.07247818
  lat: 36.70384065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000545b45daa14458c0ad2704bc165a4240c5a05dcfa14458c0e190b2ea185a4240beda519ca34458c094c55801195a42400cbdb497a34458c0c38b74f5195a424035f10ef0a44458c064833b061a5a4240c3c2ff0ca54458c09176ed1c145a424035255987a34458c03140a209145a4240e82bed79a34458c0a11d26d0165a4240545b45daa14458c0ad2704bc165a4240
  bbox:
  - -97.0725739
  - 36.7037365
  - -97.0723761
  - 36.7039192
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004168 — Marland, Charlotte, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2-story T-shaped Charlotte Marland House, Italian Renaissance Revival, low cross-gabled/hipped terracotta barrel tile roof wide soffits/brackets, stucco walls belt course, quarter-circle front porch SE cast stone balustrade, grouped 9/1 windows, 1-story garage NE.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `9b6ffb05-e091-46ae-bc3f-9798c985d726` v4, score 90.0, dist 0.0 m,
area 227.6 m², sources ['Microsoft ML Buildings']. score 90 point-in area 228; confident.
Anchor = footprint ring vertex-mean (-97.07247818, 36.70384065), never the NRHP point [-97.07254699999999, 36.70384300000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-11.52,8.44] v[-8.95,8.19] m on footprint axes
   (u at 88.2°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.8 m / total 9.2 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; cornice/parapet cap band with dentil/bracket course; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004168 Marland, Charlotte, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2-story T-shaped Charlotte Marland House, Italian Renaissance Revival, low cross-gabled/hipped terracotta barrel tile roof wide soffits/brackets, stucco walls belt course, quarter-circle front porch SE cast stone balustrade, grouped 9/1 windows, 1-story garage NE. Model: 1. Massing: footprint-rooted rect u[-11.52,8.44] v[-8.95,8.19] m on footprint axes (u at 88.2°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 227.6 m², sources ['Microsoft ML Buildings']. score 90 point-in area 228; confident. Anchor = footprint ring vertex-mean (-97.07247818, 36.70384065), never the NRHP point [-97.07254699999999, 36.70384300000006]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2-story T-shaped Charlotte Marland House, Italian Renaissance Revival, low cross-gabled/hipped terracotta barrel tile roof wide soffits/brackets, stucco walls belt course, quarter-circle front porch SE cast stone balustrade, grouped 9/1 windows, Stage-5 fix components: porch_gable, service, cornice_dentil, arches (evidence-supported: porch_gable, service, cornice_dentil, arches; unsupported/generic: none); triangles 470->754, bbox [17.7, 10.2, 22.0]->[19.8, 10.2, 22.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
