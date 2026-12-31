---
nrhp_ref: '83002386'
name: Richfield Pump House
state: idaho
county: lincoln
city: Richfield
address: SE of Richfield
gers_id: 603324a7-a30a-45a6-ad28-8ad3b8a583c7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.151046675
lat: 43.04177165
eave_height_m: 3.2
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002386
sculpt: sculpt.py
anchor:
  lon: -114.151046675
  lat: 43.04177165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009700fc53aa895cc06cd8a5fc5a85454013a6de09ac895cc08a0bf6155a8545400255922bab895cc0f7cd588f56854540bb4f4475a9895cc0d99a0876578545409700fc53aa895cc06cd8a5fc5a854540
  bbox:
  - -114.1511254
  - 43.0417041
  - -114.1509679
  - 43.0418392
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002386 — Richfield Pump House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

One-story shingled hip-roofed pump house approx. 23 by 25 feet; very dark lava rubble walls on ~2ft concrete foundation; buff brick corner/opening trim with shallow brick relieving arches; facade wide centered machinery opening flanked by two windows; rear four windows; right wall two windows; left wall centered door flanked by two windows; double-hung curved-head windows. Photo from southeast shows hip roof and arched openings.

## Match decision

Point-in-footprint candidate, but 12.7x9.0m/114m2 is about twice documented 7.0x7.6m/53m2, so documented block is inset at anchor and footprint flagged too-big; identity itself is strong.
Candidate 603324a7-a30a-45a6-ad28-8ad3b8a583c7 v4, score 90.0, dist 0.0m, area 114.2m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-114.151046675, 43.04177165), never the NRHP point [-114.15104383199997, 43.04176296800006].

## Model / stages / palette / heights

1. Massing: documented-form block 7.6x7.0m in footprint frame (u at 110.0°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.17, 0.16, 0.15, 1], roof [0.42, 0.38, 0.34, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 3.2m / total 5.4m from nomination stories/dimensions and photo proportion.

Gaps: Curved window heads simplified to plain sash with brick-trim lintel band (no fan-triangulated arch panes); exact facade compass orientation inferred from photo, not stated. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/3/3/3/2 = 2.8; Verdict: HELD; Largest discrepancy: Hip roof far too steep/tall vs shallow wide-eaved photo roof; arched openings rendered rectangular.; footprintProblem: too-big

Fix: Hip roof lowered TOTAL 5.4->4.5m with wider eaves (overhang 0.8m) per shallow wide-eaved photo roof; all documented openings rebuilt as plain segmental-arch sash (strip-built, no fan/X panes), machinery opening arched. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Footprint ~2x documented area (too-big cap); documented block inset at anchor. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Hip roof far too steep/tall vs shallow wide-eaved photo roof; arched openings rendered rectangular.
footprintProblem: too-big

Final scores: 3.5/3.5/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint ~2x documented area; hip now too shallow/flat-ridged vs pyramidal photo roof and machinery opening is a black slab.
footprintProblem: too-big
