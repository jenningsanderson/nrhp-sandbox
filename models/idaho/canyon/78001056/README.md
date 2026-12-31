---
nrhp_ref: '78001056'
name: Sterry Hall
state: idaho
county: canyon
city: Caldwell
address: College of Idaho campus
gers_id: e80633ae-c456-4879-a52b-67c7d93d96f8
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.67676495384616
lat: 43.653771692307686
eave_height_m: 9.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001056
sculpt: sculpt.py
anchor:
  lon: -116.67676495384616
  lat: 43.653771692307686
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000808e45894c2b5dc042e2c391acd34540a4af7b864b2b5dc0d79b621faed34540fa6f6fc8502b5dc020634914b5d3454059ff42ea512b5dc0f2e4e48fb3d3454011da1775522b5dc003081f4ab4d34540ed702a08542b5dc02241a7d6b1d345407657d17a532b5dc028603b18b1d3454064e94317542b5dc08e59f624b0d345406b532b02522b5dc0787fbc57add34540f5e681d94e2b5dc0d31ee516a9d345407fb61f3a4e2b5dc0eaa2320faad3454079e2dea14d2b5dc00f098442a9d345400975ecfb4b2b5dc0dec02ed4abd34540808e45894c2b5dc042e2c391acd34540
  bbox:
  - -116.6770075
  - 43.6535977
  - -116.6764847
  - 43.6539636
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001056 — Sterry Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (name match).

## Evidence (Section 7 read; Photos PDF viewed)

French Renaissance two-and-one-half-story brick hall on raised cut-stone foundation, seven bays wide with abbreviated side wings, central three bays outset with one-story cut-stone entryway, Ionic columns and entablature, truncated hipped roof with hooded dormers, cut-stone window sills, denticulated cornice, back repeats front design. Photo shows steep truncated hip roof, dormers and seven-bay brick facade.

## Match decision

Exact-name point-in-footprint candidate; 42.9x23.6m/910m2 outline is larger than seven-bay main block, modelled inset with side wings demoted; too-big.
Candidate e80633ae-c456-4879-a52b-67c7d93d96f8 v3, score 115.0, dist 0.0m, area 910.5m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Sterry Hall'"].
Anchor = footprint ring vertex-mean (-116.67676495384616, 43.653771692307686), never the NRHP point [-116.67669309299998, 43.653839342000026].

## Model / stages / palette / heights

1. Massing: documented-form block 32.0x16.0m in footprint frame (u at 137.8°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.57, 0.36, 0.28, 1], roof [0.28, 0.28, 0.31, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture brick; eave 9.4m / total 13.2m from nomination stories/dimensions and photo proportion.

Gaps: Hooded dormers approximated with gabled dormer boxes; wing extents approximate. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3.5/3.5/3/3.5/2.5 = 3.2; Verdict: HELD; Largest discrepancy: Footprint larger than seven-bay block; hooded dormers and stone trim shrunk/absent.; footprintProblem: too-big

Fix: Hooded dormers enlarged (4 front + 4 back) with hipped hoods, arched sash and stone sills; cut-stone sills under all seven-bay sash and stone entry surround; side wings shrunk/demoted so seven-bay block dominates. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Footprint larger than seven-bay block (too-big cap). Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3.5/3.5/3/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Footprint larger than seven-bay block; hooded dormers and stone trim shrunk/absent.
footprintProblem: too-big

Final scores: 3.5/3.5/3/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Footprint larger than seven-bay block; entry portico is a tiny floating slab and side wings are blank brown boxes.
footprintProblem: too-big
