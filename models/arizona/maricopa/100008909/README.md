---
nrhp_ref: '100008909'
name: Ainsworth, Eliza and Charles, House
state: arizona
county: maricopa
city: Phoenix
address: 9 East Country Club Dr.
gers_id: 5f4749fd-ecfd-4841-8dc8-77c74b4600ff
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0631723
lat: 33.4806466
eave_height_m: 6.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008909
sculpt: sculpt.py
anchor:
  lon: -112.0631723
  lat: 33.4806466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000704221020e045cc04faf946588bd404040be840a0e045cc0bccd1b2785bd40401e5036e50a045cc04b5af10d85bd4040efcb99ed0a045cc04014cc9882bd4040677e350708045cc0ff243e7782bd40409702d2fe07045cc044696ff085bd4040efffe38409045cc015e5d2f885bd4040efffe38409045cc091d26c1e87bd404059349d9d0c045cc00246973787bd404071766b990c045cc07f33315d88bd4040704221020e045cc04faf946588bd4040
  bbox:
  - -112.063357
  - 33.480544
  - -112.062988
  - 33.480725
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008909 — Ainsworth, Eliza and Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Eliza & Charles Ainsworth House by Robert Evans (adobe revival, per Gates House nomination listing Evans works); NPS stub. Modelled as stucco adobe flat-parapet main block + one-story wing with viga ends, flagged inference.

## Match decision

Chosen GERS `5f4749fd-ecfd-4841-8dc8-77c74b4600ff` v2, score 90.0, dist 0.0 m,
area 377.9 m². score 90 point-in-footprint margin 78.7; identity confident
Anchor = footprint ring vertex-mean (-112.06317230, 33.48064660), never the NRHP point [-112.06310199999996, 33.48060400000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.0 m / total 6.4 m. Palette wall [0.88, 0.8, 0.68, 1], roof [0.84, 0.79, 0.7, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): massing expanded to full footprint extent, vigas seated into north/south walls, south/east/west elevations fenestrated generically within flagged inference, blunted adobe corners. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100008909 Ainsworth, Eliza and Charles, House

Scores: 2.5/2.5/2/2.5/3.5 = 2.60
Verdict: HELD
Largest discrepancy: adobe flat-parapet form inferred from architect/era only; massive blank boxes, vigas barely legible
footprintProblem: too-small

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Weakest/inferred: NPS stub; README inference from Robert Evans adobe-revival attribution in Gates House nomination. Renders; renderer ignores stucco TEXTURE, pale flat roofs [0.84,0.79,0.70].

## Critique
Massing: two-storey main box + one-storey wing invented. Openings: regular north two-storey grid, south mostly blank, bowtie/arch panels. Features: viga ends tiny dots, band only. Materials: stucco adobe inferred capped. Footprint: identity confident point-in-fp, but modelled 32x16m vs fp 34.3x20m, south shrink.

## Regression / detail check
Regression/detail: no defining feature verified; pale flat-roof shards, blank elevations. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3/3/2.5/2.5/3.5 = 2.90
Verdict: HELD
Largest discrepancy: adobe flat-parapet form inferred from architect/era only; vigas barely legible on massive blank boxes
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Bbox expanded to footprint, regular clean openings both elevations including arched entry opposite, viga ends seated into north walls in sculpt.py, pale inset flat roofs behind parapets, no bowtie, accent dark glass only. Evidence cap unchanged: two-storey main plus wing, stucco adobe and window grid are inference from Robert Evans attribution, not documented form. Stucco texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
