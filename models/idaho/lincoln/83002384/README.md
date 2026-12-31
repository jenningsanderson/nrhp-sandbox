---
nrhp_ref: '83002384'
name: Paul, Denton J., Water Tank
state: idaho
county: lincoln
city: Dietrich
address: E of Dietrich
gers_id: 214510ce-6580-481b-bd8f-49731dd45f0d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.241883
lat: 42.908619
eave_height_m: 3.66
total_height_m: 4.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002384
sculpt: sculpt.py
anchor:
  lon: -114.241883
  lat: 42.908619
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005c5a0d897b8f5cc003cfbd874b74454050e09d7c7a8f5cc003cfbd874b74454050e09d7c7a8f5cc031b77bb94f7445405c5a0d897b8f5cc031b77bb94f7445405c5a0d897b8f5cc003cfbd874b744540
  bbox:
  - -114.241915
  - 42.908555
  - -114.241851
  - 42.908683
publishable: false
footprint_problem: wrong-shape
footprintProblem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002384 — Paul, Denton J., Water Tank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Section 7: "round water tank is about twelve feet tall and twelve feet in diameter. The plank top has been covered with concrete... Centered on the top of the tank is a roughly star-shaped concrete stand about one foot tall. On it is a block ball shaped of very dark lava about eight inches in diameter." Photo shows squat round rubble tank, flat top, small dark ball on pedestal.

## Match decision

Nearest candidate 3.5m from NRHP point but outline is a 5.2x14.2m rectangle (73.8m2), not the documented 3.66m-diameter round tank (10.5m2): ML footprint evidently merges tank with adjacent shed/yard structure. Documented cylinder inset at anchor; identity plausible by proximity, shape not trusted.
Candidate 214510ce-6580-481b-bd8f-49731dd45f0d v4, score 36.5, dist 3.5m, area 73.8m2, evidence ['dist 3.5m'].
Anchor = footprint ring vertex-mean (-114.241883, 42.908619), never the NRHP point [-114.24195114999998, 42.90870055100004].

## Model / stages / palette / heights

1. Massing: 3.66x3.66m block in footprint frame (u at 0°), roof form per evidence.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.3, 0.27, 0.24, 1], roof [0.55, 0.53, 0.5, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 3.66m / total 4.15m.

Gaps: Star-shaped stand simplified to square concrete pedestal; ball as short dark cylinder. Exact centre within merged footprint unverified.

## Fix round (stage 5)

Judge (stage 3): Scores: 4/4/3.5/3/2 = 3.3; Verdict: HELD; Largest discrepancy: Footprint is a merged 5.2x14.2m rectangle, not the documented 3.66m round tank; walls read near-black vs light rubble stone.; footprintProblem: wrong-shape

Fix: Lightened rubble-stone wall from near-black to light stone, concrete top lightened, rubble coursing rings and crossed-arm star-plan stand added. Documented 3.66m round cylinder already inset at anchor. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Merged 5.2x14.2m footprint is not the tank (wrong-shape, footprint fit 2 cap); exact centre within merged outline unverified. Held honestly. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 4/4/3.5/3/2 = 3.3
Verdict: HELD
Largest discrepancy: Footprint is a merged 5.2x14.2m rectangle, not the documented 3.66m round tank; walls read near-black vs light rubble stone.
footprintProblem: wrong-shape

Final scores: 4/4/3.5/3.5/2 = 3.4
Verdict: HELD
Largest discrepancy: Merged 5.2x14.2m footprint is not the documented 3.66m round tank; regular coursing rings are invented vs irregular rubble.
footprintProblem: wrong-shape
