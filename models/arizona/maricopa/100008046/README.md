---
nrhp_ref: '100008046'
name: Wranglers Roost
state: arizona
county: maricopa
city: Phoenix
address: 2500 West New River Rd.
gers_id: 1dbed13f-e753-4917-a5b7-8a37939c9cb7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.11428128
lat: 33.92325568
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008046
sculpt: sculpt.py
anchor:
  lon: -112.11428128
  lat: 33.92325568
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000088dc67f052075cc0ed16dc6a31f64040b289271653075cc02c4da5fa29f640406bf706ba51075cc08b55dee929f640408339d5b551075cc085645ccc2af64040960c5b0e4f075cc04375ceaa2af64040960c5b0e4f075cc09dc0cf132af640401448e4164e075cc0cd446c0b2af64040a3d4b9fd4d075cc0ed4a260230f64040ae4e290a4f075cc0bec6890a30f64040960c5b0e4f075cc0352b36412ff64040005bb97251075cc0a69e605a2ff6404030df556a51075cc04c1f155a31f6404088dc67f052075cc0ed16dc6a31f64040
  bbox:
  - -112.1144462
  - 33.9231541
  - -112.1141352
  - 33.9233831
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008046 — Wranglers Roost

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Wranglers Roost dude ranch 1930s, original rock structure expanded late 1960s resort (Wikipedia/county; NPS stub). Main rock building + additions; three footprints overlap NR polygon, largest central chosen, others are secondary resort buildings.

## Match decision

Chosen GERS `1dbed13f-e753-4917-a5b7-8a37939c9cb7` v2, score 30.0, dist 57.6 m,
area 541.1 m². polygon-overlap 1.00 score 30, chosen 541m2 central main building over 217/491m2 secondary; identity_held complex
Anchor = footprint ring vertex-mean (-112.11428128, 33.92325568), never the NRHP point [-112.11359763515345, 33.92360492091645].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 3.4 m / total 5.4 m. Palette wall [0.72, 0.62, 0.5, 1], roof [0.42, 0.34, 0.28, 1], texture stone;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): massing expanded to full north/west footprint extent, darker rock palette with coursing bands and corner quoins, porch attached on wood posts, stone chimney seated. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100008046 Wranglers Roost

Scores: 3/2.5/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: complex choice: modelled main block omits north/west footprint extent and rock construction is not legible
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
NPS stub; README cites Wikipedia/county: 1930s dude ranch, original rock structure expanded late-1960s, three footprints overlap polygon, largest central chosen. Renders; renderer ignores stone TEXTURE, wall default beige vs palette [0.72,0.62,0.50].

## Critique
Massing: gable main + shed wing + porch, plausible ranch but additions simplified. Openings: sparse invented windows/door, bowtie. Features: porch slab on accent-black posts, small chimney; rock texture/material distinction absent in render. Materials: stone capped by texture-ignore/palette. Footprint: complex identity_held, modelled -12..13/-9..8 vs fp -15.2..13.5/-11.2..14.1, substantial shrink.

## Regression / detail check
Regression/detail: porch posts attached, shed/gable roof shards intersect; no signage/defining rock detail. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3/3/2.5/2.5/3 = 2.80
Verdict: HELD
Largest discrepancy: complex choice among overlapping ranch footprints and rock construction not legible in model/render
footprintProblem: complex

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Bbox expanded toward full footprint extent, porch roof/beam attached to wall on wood posts, openings small clean rectangles front+opposite, chimney seated, no bowtie, accent dark glass only. Still main-block-plus-additions simplification of a 1930s rock dude ranch expanded in late 1960s; stone TEXTURE ignored and wall palette reads beige, so defining rock material/features capped. Identity_held complex.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
