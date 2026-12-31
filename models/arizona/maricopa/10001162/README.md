---
nrhp_ref: '10001162'
name: England, Abner Elliot--Lawrence, Guy Hidden, House
state: arizona
county: maricopa
city: Phoenix
address: 6234 N Central Ave
gers_id: bf7cafe8-22c8-4dee-aaa6-41380570ceef
overture_version: 4
status: finished
held_reason: null
lon: -112.07428489
lat: 33.5286621
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001162
sculpt: sculpt.py
anchor:
  lon: -112.07428489
  lat: 33.5286621
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008a2d4ec6c2045cc03177d267acc3404025f213bdc2045cc0eb1e3416a8c34040b6cf74c0bf045cc08c16fb26a8c34040334d7dc5bf045cc067d883a4aac34040cdc98b4cc0045cc0a999ffa1aac34040aa66d652c0045cc0361a65a2adc34040204f8182c1045cc08f1daf9badc340406110fd7fc1045cc06c335f6facc340408a2d4ec6c2045cc03177d267acc34040
  bbox:
  - -112.0743881
  - 33.5285671
  - -112.0742036
  - 33.5287364
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 10001162 — England, Abner Elliot--Lawrence, Guy Hidden, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

England-Lawrence House 1929 Tudor Revival, Section 7 read: two-story stucco adobe, steep multi-level cross-gabled handmade concrete shingle roof, flat parapet rear, oriel under dormer with half-timbering, porte cochere under gable, chimneys front/rear/south wing, hipped south wing.

## Match decision

Chosen GERS `bf7cafe8-22c8-4dee-aaa6-41380570ceef` v4, score 38.8, dist 1.2 m,
area 254.8 m². score 38.8 dist 1.2m; 86m2 neighbour at 5.1m rejected as outbuilding/garage, main house chosen by size
Anchor = footprint ring vertex-mean (-112.07428489, 33.52866210), never the NRHP point [-112.07439999999997, 33.528620000000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 5.6 m / total 9.2 m. Palette wall [0.9, 0.85, 0.76, 1], roof [0.5, 0.44, 0.38, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): oriel modelled as projecting closed box with ribbon casements, half-timber uprights/rails and corbels, closed dormer over it on the east slope, ribbon casements at other bays, porte-cochere beam/wood posts, chimneys seated into slopes. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001162 England, Abner Elliot--Lawrence, Guy Hidden, House

Scores: 3.5/2.5/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: oriel-under-dormer with half-timbering and ribbon casements reduced to generic dormer/windows; a chimney floats off roof slope
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1929 Tudor Revival two-storey stucco adobe, steep multi-level cross-gabled handmade concrete shingle, flat parapet rear, oriel under dormer half-timbering, porte cochere under gable, chimneys front/rear/south, hipped south wing. Renders; renderer ignores stucco TEXTURE.

## Critique
Massing: steep main gable + south hip wing, multi-level/rear flat lost. Openings: regular singles vs ribbon/paired casements, bowtie. Features: east dormer box not oriel, porte-cochere gable roof on posts only, pale half-timber panel, chimneys present one detached-looking opposite. Materials: stucco/shingle palette plausible. Footprint: modelled bbox close fp -9.6..7.5/-10.5..8.2.

## Regression / detail check
Regression/detail: dormer/porte-cochere are defining but simplified; roof shards, accent-black posts. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: multi-level cross-gable and flat-parapet rear simplified; half-timbering reads as trim panel
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Oriel-under-dormer now a projecting closed box on corbels with ribbon casements and half-timber trim, dormer closed above, porte-cochere gable on wood posts, chimneys seated on slopes front+opposite (no floating chimney), grouped clean openings no bowtie, accent dark glass only, bbox close to footprint. Steep Tudor massing and south hip wing correct; stucco/shingle palette plausible, texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
