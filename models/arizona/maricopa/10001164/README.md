---
nrhp_ref: '10001164'
name: Conway, Colonel Edward Power, House
state: arizona
county: maricopa
city: Phoenix
address: 7625 N 10th St
gers_id: 969ed7dd-5ef8-4914-bb73-dae22e317727
overture_version: 2
status: finished
held_reason: null
lon: -112.06063143
lat: 33.54747261
eave_height_m: 6.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001164
sculpt: sculpt.py
anchor:
  lon: -112.06063143
  lat: 33.54747261
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000002789809ee1035cc036afeaac16c640405d9fde31e1035cc048ecc9b216c6404087359545e1035cc0e1b88c9b1ac6404062708390e2035cc0164218891ac6404033bed474e2035cc096bd5b0f15c640407493bd4ae3035cc072439d0315c640401b796a3fe3035cc0082351c312c64040b03bdd79e2035cc097dd38ce12c640401b65fd66e2035cc0b7781d160fc64040e08096aee0035cc0932c712e0fc640408d823babe0035cc06ac768780ec64040d5905d0ee0035cc03a43cc800ec64040288fb811e0035cc08d2782380fc640409a057f64df035cc0f262bc410fc640405e770481df035cc0de55b4de14c64040a57c5237e1035cc0966137c714c64040f87aad3ae1035cc0bfc63f7d15c640404bec3598e1035cc04249377815c640402789809ee1035cc036afeaac16c64040
  bbox:
  - -112.0607478
  - 33.5473166
  - -112.0605098
  - 33.547687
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

# 10001164 — Conway, Colonel Edward Power, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Conway House 1929 Monterey Revival, Section 7 read: painted brick, central two-story low-pitch wood-shingle gable, one-story north/south wings flat parapet, front/west facade 118ft, second-floor balcony square posts + iron balustrade, multi-light casements, chimneys central+south+rear.

## Match decision

Chosen GERS `969ed7dd-5ef8-4914-bb73-dae22e317727` v2, score 38.9, dist 1.1 m,
area 498.8 m². score 38.9 dist 1.1m margin 34.6; identity confident
Anchor = footprint ring vertex-mean (-112.06063143, 33.54747261), never the NRHP point [-112.060714427, 33.54752697200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.0 m / total 7.8 m. Palette wall [0.92, 0.89, 0.84, 1], roof [0.52, 0.44, 0.36, 1], texture brick;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): east elevations fenestrated both floors and wings, rear sleeping porch with shed roof/posts/rail attached east, balcony French doors replacing window stack, wing roofs true pale flat inset behind parapets, rear chimney added. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001164 Conway, Colonel Edward Power, House

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: rear sleeping porch/east elevations omitted and flat wing roofs read as brown inset pyramids; balcony over generic door/window stack
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1929 Monterey Revival painted brick, central two-storey low-pitch wood-shingle step-down gable, one-storey north/south flat-parapet wings, west facade 118ft, second-floor balcony square posts iron balustrade French doors, multi-light casements, chimneys central/south/rear, rear sleeping porch shed roof. Renders; renderer ignores brick TEXTURE.

## Critique
Massing: central gable + flat wings, horizontal emphasis correct, step-down absent. Openings: west regular casements both floors/wings, east sparse upper only, bowtie, no multi-light. Features: balcony deck/rail/posts/roof present west; sleeping porch/rear chimney absent. Materials: painted-brick pale wall/wood-shingle roof palette good. Footprint: modelled v extent matches fp, east shrink ~2.3m.

## Regression / detail check
Regression/detail: balcony defining feature present; flat-roof inset triangulation shards, accent-black rail/posts. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: step-down central gable absent and pale inset wing roofs read with pyramidal triangulation lines
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

East/rear elevations now modelled: east wing and central openings both floors, rear sleeping porch east with shed roof seated on wall/posts, rail and beam, balcony deck/rail/posts/roof with French doors and no window stack behind, chimneys central/south/rear seated, clean multi-light casement panels no bowtie, accent dark glass only. Central gable plus flat-parapet wings and painted-brick/wood-shingle palette match Section 7; brick texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
