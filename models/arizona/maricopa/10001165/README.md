---
nrhp_ref: '10001165'
name: Bohn, Louis J. and Lee, Gertrude, House
state: arizona
county: maricopa
city: Phoenix
address: 750 E Northern Ave
gers_id: 7550c2b3-54da-4bf1-89b8-d1e2f3ddd496
overture_version: 2
status: finished
held_reason: null
lon: -112.06471493
lat: 33.55297662
eave_height_m: 6.4
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001165
sculpt: sculpt.py
anchor:
  lon: -112.06471493
  lat: 33.55297662
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000000bd1217024045cc0069c4aabc6c640400ba30f4c24045cc02f1bf8acc6c640407cff305324045cc0bd2bcc8cc8c64040296096d123045cc0cf68ab92c8c64040ca4054d023045cc05e995c31c8c6404024021fcd22045cc0ed53443cc8c64040363ffed222045cc03f4c67ccc9c640409ab91b9f24045cc075d5f2b9c9c640402f79f29f24045cc0997dc3e9c9c640404600dcd124045cc06ffe15e8c9c64040116047d224045cc0876ef607cac64040521e279625045cc0b6f292ffc9c64040ff08c38025045cc078d32d3bc4c64040e2b034f023045cc0840b1e4bc4c64040530d56f723045cc0c422861dc6c6404017f2086e24045cc047a57d18c6c640400bd1217024045cc0069c4aabc6c64040
  bbox:
  - -112.0647941
  - 33.5528635
  - -112.0646241
  - 33.5530405
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 10001165 — Bohn, Louis J. and Lee, Gertrude, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Bohn-Lee House 1928-29 Pueblo Revival, Section 7 read: L-plan stucco adobe, flat roof behind blunted parapet, central two-story bay west with arched entrance + dual arched windows, one-story wings, balconies over wings, large fireplace chimney south facade + stove chimney.

## Match decision

Chosen GERS `7550c2b3-54da-4bf1-89b8-d1e2f3ddd496` v2, score 54.9, dist 3.7 m,
area 186.0 m². score 54.9 dist 3.7m name-sim 0.74 margin 36.9; identity confident
Anchor = footprint ring vertex-mean (-112.06471493, 33.55297662), never the NRHP point [-112.06483048399997, 33.55291209600006].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.4 m / total 6.7 m. Palette wall [0.9, 0.84, 0.72, 1], roof [0.85, 0.81, 0.73, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): vigas seated into west/south walls, triple windows flanking central bay, paired wing windows, buttresses, balconet with deck/rail/columns before dual arches, north wing flat parapet roof. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001165 Bohn, Louis J. and Lee, Gertrude, House

Scores: 3/2.5/2/3.5/4 = 3.00
Verdict: HELD
Largest discrepancy: vigas float detached over south wing; triple/paired front windows, buttresses and balconet absent
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1928-29 Pueblo Revival L-plan stucco adobe, flat roof blunted parapet/corners, central two-storey west bay arched entrance dual arched windows Churrigueresque column balconet, triple windows flanking, buttresses, paired wing windows, balconies, large south fireplace chimney + stove chimney. Renders; renderer ignores stucco TEXTURE, pale flat roofs.

## Critique
Massing: L/stepped flat boxes plus thin north wall strip, sharp not blunted corners. Openings: centre arch door/dual arches present, flanking singles not triple/paired, bowtie. Features: south balcony/chimneys present; vigas misplaced south face floating dots, balconet/buttresses absent. Materials: stucco palette good. Footprint: modelled bbox close fp -7.3..8.4/-12.5..7.1.

## Regression / detail check
Regression/detail: floating vigas are clear defect; pale flat-roof envelope shards, accent-black rail. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: blunted parapet corners, balconet and Churrigueresque column detail simplified; pale inset flat roofs
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Floating vigas gone — vigas seated, triple windows flanking central bay and paired wing windows present, buttresses flanking arched entrance with dual arched windows, balconies/rails and large south plus stove chimneys seated, clean panels front+opposite no bowtie, accent dark glass only, bbox close to footprint. L-plan stepped Pueblo massing and stucco palette match Section 7; texture ignored by renderer.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
