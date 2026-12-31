---
nrhp_ref: '83002393'
name: Purdum Livery Stable
state: idaho
county: lincoln
city: Shoshone
address: 113 N. Rail St., E.
gers_id: fb3920e8-2501-48d5-af79-51ddc819f220
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.40545046
lat: 42.935924719999996
eave_height_m: 4.3
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002393
sculpt: sculpt.py
anchor:
  lon: -114.40545046
  lat: 42.935924719999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000007fb7e5c8ef995cc0845c4eaece774540ddf8c907f3995cc0f4af9b08d1774540c423f1f2f4995cc02704615dcb774540b8d4f7d0f4995cc04537b176ca77454090a6d5ebf1995cc09983fb5cc87745407fb7e5c8ef995cc0845c4eaece774540
  bbox:
  - -114.4055755
  - 42.9358021
  - -114.4052603
  - 42.9360667
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 83002393 — Purdum Livery Stable

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: medium-high (address, name reuse, area).

## Evidence (Section 7 read; Photos PDF viewed)

One-story livery stable approx. 43 by 120 feet, facade on narrower dimension, composition roof behind false wooden front, shallow gable with rounded ridge, recessed centered double panelled doors, dressed-stone columns flanking entrance and at facade corners, double display windows flanking entrance, mezzanine windows of many small panes above, decorative metal siding and cornice above, no openings on right wall, rear double door. Photo shows false front, display windows and long side wall.

## Match decision

Candidate named Valley Country Store 6.6m from point, area 426m2 close to documented 480m2 but 23.9x18.0m vs documented 36.6x13.1m, so plan is wrong-shape; modelled as long block within footprint extents, not overscaled to 36m.
Candidate fb3920e8-2501-48d5-af79-51ddc819f220 v2, score 33.4, dist 6.6m, area 426.1m2, evidence ['dist 6.6m'].
Anchor = footprint ring vertex-mean (-114.40545046, 42.935924719999996), never the NRHP point [-114.40545083899997, 42.93575755900008].

## Model / stages / palette / heights

1. Massing: documented-form block 23.0x13.0m in footprint frame (u at 63.5°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.24, 0.22, 0.2, 1], roof [0.55, 0.53, 0.5, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 4.3m / total 5.8m from nomination stories/dimensions and photo proportion.

Gaps: Rounded ridge and purple mezzanine panes simplified; depth compressed to footprint. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/3/2.5/3/2 = 2.7; Verdict: HELD; Largest discrepancy: Plan 23.9x18m vs documented 36.6x13.1m; false front too low and display windows are horizontal strips.; footprintProblem: wrong-shape

Fix: False front raised TOTAL 5.8->6.7m with cornice and decorative metal-siding ribs; display windows rebuilt as paired tall panes with small-pane mezzanine row (no horizontal strips); plan lengthened/narrowed within footprint extents (23.8x11.6m); stone lightened. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Plan still compressed vs documented 36.6x13.1m (wrong-shape cap); not overscaled beyond footprint. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3/3/2.5/3/2 = 2.7
Verdict: HELD
Largest discrepancy: Plan 23.9x18m vs documented 36.6x13.1m; false front too low and display windows are horizontal strips.
footprintProblem: wrong-shape

Final scores: 3.5/3.5/3.5/3/2 = 3.1
Verdict: HELD
Largest discrepancy: Plan compressed vs documented 36.6x13.1m; long side walls blank and false front still low relative to photo.
footprintProblem: wrong-shape
