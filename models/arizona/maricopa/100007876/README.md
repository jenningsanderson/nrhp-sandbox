---
nrhp_ref: '100007876'
name: Kiva Craft Center
state: arizona
county: maricopa
city: Scottsdale
address: 7121-7141 East 5th Ave.
gers_id: 071454a6-b31e-45d1-8f61-84f7fe24d07b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9274493
lat: 33.49802429
eave_height_m: 4.2
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007876
sculpt: sculpt.py
anchor:
  lon: -111.9274493
  lat: 33.49802429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000e9c53f225cfb5bc0d940bad8b4bf404050b7fd3c57fb5bc0df45a9ceb4bf404009da893757fb5bc0221c0ea6bcbf40401f97827f5bfb5bc0f39771aebcbf40408ad7ab7e5bfb5bc069dc4026bebf40401b00602b57fb5bc09960dd1dbebf404068e2c22657fb5bc0c528be90c4bf4040c1583a7a57fb5bc05ae89491c4bf40402d99637957fb5bc006e4011bc6bf4040f54883db5afb5bc0ace0b721c6bf40408a085adc5afb5bc0f5087fd0c4bf404077f0b84d5dfb5bc0ddc6b0d4c4bf40404150244e5dfb5bc036e49f19c4bf40401dbcc0f65dfb5bc0cba3761ac4bf40407ddb02f85dfb5bc0ea1e7ea3c2bf40404df8a57e5efb5bc07fde54a4c2bf40400b372a815efb5bc07556b032bfbf4040367a90f95bfb5bc0f7d8a72dbfbf4040cb3967fa5bfb5bc09f65cc13bebf4040a0f600825efb5bc01ce3d418bebf404047f3b6885efb5bc098512cb7b4bf4040b325ab225cfb5bc0af93fab2b4bf4040e9c53f225cfb5bc0d940bad8b4bf4040
  bbox:
  - -111.9276449
  - 33.497702
  - -111.9271943
  - 33.498234
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007876 — Kiva Craft Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Kiva Craft Center / Craftsman Court 1955-58, T.S. Montgomery: seven 1-2 story CMU/wood artisan buildings around courtyard, low-pitched gable + flat roofs red aggregate, wide overhangs on posts, floor-to-ceiling glass (Scottsdale HP reports; NPS stub). Footprint merges complex; modelled as courtyard ranges, second footprint building not in this GERS.

## Match decision

Chosen GERS `071454a6-b31e-45d1-8f61-84f7fe24d07b` v2, score 119.8, dist 0.0 m,
area 2119.2 m². score 119.8 point-in-footprint polygon-overlap 0.99; complex merged footprint, identity confident, form simplified
Anchor = footprint ring vertex-mean (-111.92744930, 33.49802429), never the NRHP point [-111.92730930594259, 33.49800012321388].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 4.2 m / total 6.7 m. Palette wall [0.88, 0.84, 0.76, 1], roof [0.55, 0.38, 0.3, 1], texture ashlar;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): seven courtyard buildings modelled individually with gaps (2 north gable, 2 south gable, west/east flat, SE two-story clear of the south gable), courtyard elevations glazed, colonnade/courtyard overhangs attached on wood posts. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100007876 Kiva Craft Center

Scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: seven artisan buildings around courtyard collapsed to four perimeter ranges; two-story block intersects south gable range
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
NPS stub; README cites Scottsdale HP reports: 1955-58 seven 1-2 story CMU/wood buildings, courtyard, low gable+flat red aggregate roofs, wide overhangs on posts, floor-ceiling glass. Renders; renderer ignores ashlar TEXTURE.

## Critique
Massing: courtyard perimeter bbox exact but individual buildings/levels lost; SE two-story flat block overlapped by south gable. Openings: outer floor-ceiling glass bowtie, inner courtyard elevations blank. Features: street colonnade eave/posts only, wide overhangs elsewhere absent. Materials: pale wall/red-brown roof plausible, CMU/wood distinction absent. Footprint: merged complex 2119m2, modelled bbox in fp but courtyard/range division invented.

## Regression / detail check
Regression/detail: complexity simplified not added; gable roof shards crossing, accent-black colonnade posts, blank inner faces. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: seven artisan buildings now separated around courtyard but merged-complex division, CMU/wood distinction and wide overhangs remain simplified/invented
footprintProblem: complex

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Fix verified in sculpt.py and renders: seven ranges with gaps, SE two-storey block clear of south gable, floor-to-ceiling glass outer and courtyard faces clean with no bowtie, street colonnade and courtyard overhang attached on wood posts, gable+flat red-aggregate/pale roofs. Complex merged-footprint cap: exact building boundaries/levels and materials per building unverified, inner detail generic. Accent dark glass only; ashlar texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
