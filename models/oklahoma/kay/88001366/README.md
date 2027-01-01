---
nrhp_ref: '88001366'
name: Blackwell Armory
state: oklahoma
county: kay
city: Blackwell
address: Sixth and Doolin Sts.
gers_id: e07cb01f-5973-45ce-8093-067142a8b131
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.2915483
lat: 36.81109185
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001366
sculpt: sculpt.py
anchor:
  lon: -97.2915483
  lat: 36.81109185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a32e36da55258c085991139d8674240ae98b624ac5258c009eef60fd8674240c0a78306ac5258c0d333187ecb6742407c41b04fa55258c050df32a7cb6742406a32e36da55258c085991139d8674240
  bbox:
  - -97.2917568
  - 36.8108976
  - -97.2913398
  - 36.8112861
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

# 88001366 — Blackwell Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. Blackwell Armory WPA two-story essentially rectangular native stone drill floor arched/barrel roof elsewhere flat, stepped front parapet flag; boundary 141x150ft.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `e07cb01f-5973-45ce-8093-067142a8b131` v4, score 90.0, dist 0.0 m,
area 1549.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 1549; confident.
Anchor = footprint ring vertex-mean (-97.29154830, 36.81109185), never the NRHP point [-97.29138266199999, 36.811157997000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.21,21.21] v[-18.26,18.26] m on footprint axes
   (u at -89.1°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.6 m / total 11.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001366 Blackwell Armory
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Blackwell Armory WPA two-story essentially rectangular native stone drill floor arched/barrel roof elsewhere flat, stepped front parapet flag; boundary 141x150ft. Model: 1. Massing: footprint-rooted rect u[-21.21,21.21] v[-18.26,18.26] m on footprint axes (u at -89.1°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1549.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area 1549; confident. Anchor = footprint ring vertex-mean (-97.29154830, 36.81109185), never the NRHP point [-97.29138266199999, 36.811157997000066]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. Blackwell Armory WPA two-story essentially rectangular native stone drill floor arched/barrel roof elsewhere flat, stepped front parapet flag; boundary 141x150ft. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429). Mapillary searched Stage-5 fix components: parapet, arches, pilaster, transom_sill (evidence-supported: parapet, arches; unsupported/generic: pilaster, transom_sill); triangles 684->772, bbox [38.2, 11.0, 43.4]->[38.2, 11.0, 43.4] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
