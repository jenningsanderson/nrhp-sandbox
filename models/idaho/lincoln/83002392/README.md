---
nrhp_ref: '83002392'
name: Turner, John G., House
state: idaho
county: lincoln
city: Richfield
address: W of Richfield
gers_id: d226566c-0b9a-4ef6-a0e6-fbf4268e183f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.24030528750001
lat: 43.005092787500004
eave_height_m: 3.9
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002392
sculpt: sculpt.py
anchor:
  lon: -114.24030528750001
  lat: 43.005092787500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000056abc0da628f5cc0c9d8bfa1a6804540c866a263628f5cc0dcab45faa3804540f3f1bf4b5f8f5cc0ac973a23a580454058ce39d35f8f5cc08c16fb26a8804540c3f4bd86608f5cc00938dfe3a7804540160a229c608f5cc0803a2f5fa880454027fcadf8618f5cc0633b29dda780454033ef82d2618f5cc06327bc04a780454056abc0da628f5cc0c9d8bfa1a6804540
  bbox:
  - -114.2404086
  - 43.0050042
  - -114.2401914
  - 43.0051383
publishable: false
footprint_problem: unsure-match
footprintProblem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002392 — Turner, John G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Section 7: "one-story with a basement, and it measures approximately 25 by 33 feet. It has a hipped roof covered with red composition shingles... two red brick chimneys, one at each juncture of the roof ridges... inset porch, approximately eight by eight feet, on the left corner of the front exposure... pair of double-hung windows" on facade and left wall; rear bulkhead cellar door and door. Photo: stone cottage, hip roof, inset porch left, boarded paired facade window.

## Match decision

Sole candidate, 46.1m from NRHP point, 171.7m2 vs documented 76.7m2 (25x33ft): about 2.2x, evidently merged with outbuilding/vegetation or wrong building. No nearer alternative exists in candidate set, so documented block is inset at anchor and match flagged unsure-match, anchor unverified.
Candidate d226566c-0b9a-4ef6-a0e6-fbf4268e183f v4, score 0.0, dist 46.1m, area 171.7m2, evidence [].
Anchor = footprint ring vertex-mean (-114.24030528750001, 43.005092787500004), never the NRHP point [-114.24056611499998, 43.00550993200005].

## Model / stages / palette / heights

1. Massing: 10.06x7.62m block in footprint frame (u at 0°), roof form per evidence.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.28, 0.25, 0.22, 1], roof [0.48, 0.22, 0.16, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 3.9m / total 6.0m.

Gaps: Facade compass orientation inferred (modelled front to south); porch shown as columned inset corner, not a true recess cut; basement windows omitted above grade line except foundation band; identity not proven.

## Fix round (stage 5)

Judge (stage 3): Scores: 3.5/3.5/2.5/3.5/2 = 3.0; Verdict: HELD; Largest discrepancy: Sole candidate 46m away at 2.2x documented area; inset corner porch barely modelled.; footprintProblem: unsure-match

Fix: Inset 8x8ft corner porch now modelled as shadowed recess with door/sash at its back, columns at recess mouth, entablature, balustrade, floor and step; stone wall lightened. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Sole candidate 46m away at 2.2x documented area (unsure-match, footprint fit 2 cap); identity not proven, no certainty fabricated. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3.5/3.5/2.5/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: Sole candidate 46m away at 2.2x documented area; inset corner porch barely modelled.
footprintProblem: unsure-match

Final scores: 3.5/3.5/3/3.5/2 = 3.1
Verdict: HELD
Largest discrepancy: Sole candidate 46m away at 2.2x documented area, identity unproven; red-brick chimneys reduced to tiny caps.
footprintProblem: unsure-match
