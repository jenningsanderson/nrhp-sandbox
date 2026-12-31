---
nrhp_ref: '11000043'
name: Temple Beth Israel
state: arizona
county: maricopa
city: Phoenix
address: 122 E Culver St
gers_id: 25bb116a-b92f-4cea-8dc3-486cd8e53e64
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07173668
lat: 33.46297977
eave_height_m: 6.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000043
sculpt: sculpt.py
anchor:
  lon: -112.07173668
  lat: 33.46297977
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000dd5218a595045cc0b9ed314745bb40402667727b93045cc0242e5b4645bb40402667727b93045cc04ccfaa8548bb4040f594e6a095045cc0e18e818648bb4040f594e6a095045cc09439f13048bb4040816b38769a045cc0bdb89e3248bb4040816b38769a045cc00d20d7e143bb4040285481a499045cc0786000e143bb4040285481a499045cc08b47f31142bb4040044a54b99a045cc08b47f31142bb4040044a54b99a045cc016855d143dbb40406486d73f99045cc081c586133dbb40406486d73f99045cc03e54bf7740bb4040b8fafbd698045cc03e54bf7740bb4040b8fafbd698045cc05e4bc8073dbb404083ed71f096045cc0c98bf1063dbb404083ed71f096045cc0435376fa41bb404060178f9c96045cc0435376fa41bb404060178f9c96045cc09074bcb843bb4040bf396dd795045cc09074bcb843bb4040bf396dd795045cc019ba23ad42bb4040dd6cbdf094045cc085fa4cac42bb4040dd6cbdf094045cc0e3fc4d2844bb4040dd5218a595045cc078bc242944bb4040dd5218a595045cc0b9ed314745bb4040
  bbox:
  - -112.0719436
  - 33.4627999
  - -112.0715016
  - 33.4631508
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000043 — Temple Beth Israel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Temple Beth Israel 1921 Romanesque Revival + 1936 classroom wing + 1957 Fellowship Hall, Section 7 read: stucco over brick, U-plan, Main Hall gabled front with arched central entry, parapet gable with projecting arches/tiles, lancet pair with iron grilles, circular windows, large wood windows sides. Footprint merges all three episodes.

## Match decision

Chosen GERS `25bb116a-b92f-4cea-8dc3-486cd8e53e64` v2, score 90.0, dist 0.0 m,
area 1000.4 m². score 90 point-in-footprint margin 87; merged complex footprint, identity confident
Anchor = footprint ring vertex-mean (-112.07173668, 33.46297977), never the NRHP point [-112.07173352199999, 33.46284182900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.5 m / total 9.2 m. Palette wall [0.9, 0.85, 0.76, 1], roof [0.58, 0.4, 0.32, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): parapet gable modelled on south front (stepped parapet, projecting arch trim with tile infill, circular window), lancet grilles, tall arched tripartite side windows, Fellowship Hall pale flat roof behind parapet, ranges to footprint extent. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 11000043 Temple Beth Israel

Scores: 3/2.5/2/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: merged three-episode complex simplified; parapet-gable projecting arches/tiles and tall arched tripartite side windows absent
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1921 Romanesque Revival + 1936 classroom wing + 1957 Fellowship Hall, stucco over brick U-plan, Main Hall gabled south front arched entry, parapet gable projecting arches/tiles, lancet pair iron grilles, circular windows, large wood/tall arched tripartite side windows. Renders; renderer ignores stucco TEXTURE.

## Critique
Massing: main gable + classroom gable + rear flat hall with courtyard gap, episodes legible. Openings: south arch/lancets/one disc present small, side rectangles not tripartite arched, bowtie. Features: steps/band only, gable ornament/grilles absent. Materials: stucco palette, roof brown; Fellowship flat roof brown slab reads pitched. Footprint: merged 1000m2 cap, modelled shrink vs fp -19.2..21.8/-19.9..18.9.

## Regression / detail check
Regression/detail: defining gable ornament missing; gable/flat roof shards. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: merged three-episode complex simplified despite parapet-gable and tripartite fixes
footprintProblem: merged

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Parapet gable now stepped wall following gable with projecting arch trim and tile infill, circular window, lancet pair with grille bars, tall arched tripartite side windows both halls, Fellowship Hall pale inset flat roof behind parapet, bbox expanded to merged footprint, clean panels no bowtie, accent dark glass only. Merged 1921/1936/1957 complex cap: episode junctions and ornament remain simplified. Stucco texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
