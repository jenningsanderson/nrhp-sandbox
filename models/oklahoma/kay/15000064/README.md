---
nrhp_ref: '15000064'
name: St. John Baptist Church and Rectory
state: oklahoma
county: kay
city: Ponca City
address: 1009 S. 11th St.
gers_id: 27a7c163-5b7f-454c-a182-6f6403bf05de
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.07086028
lat: 36.69308365
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000064
sculpt: sculpt.py
anchor:
  lon: -97.07086028
  lat: 36.69308365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000050b5ccd8864458c01e3d34e2b8584240e8ddb3098b4458c084a6800fb9584240bf750f1a8b4458c050e7e50bb5584240f1ac93e9864458c0eb7d99deb458424050b5ccd8864458c01e3d34e2b8584240
  bbox:
  - -97.0709901
  - 36.6930197
  - -97.0707304
  - 36.6931476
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

# 15000064 — St. John Baptist Church and Rectory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. St John Baptist Church 1927-early1930s ~45x94ft 1-story+basement+balcony front-gabled asphalt roof narrow eaves dark red brick rear gable wood siding concrete/rubble foundation west primary; rectory stone Craftsman + stone garage separate, not modelled.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `27a7c163-5b7f-454c-a182-6f6403bf05de` v4, score 38.7, dist 1.3 m,
area 309.3 m², sources ['Microsoft ML Buildings']. score 38.7 dist 1.3 area 309 22.8x13.5m church width matches, length truncated; cand1 209m2 rectory rejected. identity complex flag.
Anchor = footprint ring vertex-mean (-97.07086028, 36.69308365), never the NRHP point [-97.07089399999995, 36.69301100000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-11.42,11.42] v[-6.77,6.77] m on footprint axes
   (u at -1.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 5.8 m / total 9.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): balcony/veranda/screen railing rhythm with head band; service/garage bay door with header on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000064 St. John Baptist Church and Rectory
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. St John Baptist Church 1927-early1930s ~45x94ft 1-story+basement+balcony front-gabled asphalt roof narrow eaves dark red brick rear gable wood siding concrete/rubble foundation west primary; rectory stone Craftsman + stone garage separate, not modelled. Model: 1. Massing: footprint-rooted rect u[-11.42,11.42] v[-6.77,6.77] m on footprint axes (u at -1.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 38.7, dist 1.3 m, area 309.3 m², sources ['Microsoft ML Buildings']. score 38.7 dist 1.3 area 309 22.8x13.5m church width matches, length truncated; cand1 209m2 rectory rejected. identity complex flag. Anchor = footprint ring vertex-mean (-97.07086028, 36.69308365), never the NRHP point [-97.0 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. St John Baptist Church 1927-early1930s ~45x94ft 1-story+basement+balcony front-gabled asphalt roof narrow eaves dark red brick rear gable wood siding concrete/rubble foundation west primary; rectory stone Craftsman + stone garage separate, not modelled. Cache: Stage-5 fix components: balcony, service, arches, pilaster (evidence-supported: balcony, service, arches; unsupported/generic: pilaster); triangles 572->796, bbox [24.7, 10.4, 14.6]->[24.7, 10.4, 14.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
