---
nrhp_ref: '13000002'
name: Nampa Valley Grange No.131
state: idaho
county: canyon
city: Nampa
address: 203 5th Ave., S.
gers_id: df0a5a26-8a03-42de-8d27-177822fe2107
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.56989924999999
lat: 43.5848185
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000002
sculpt: sculpt.py
anchor:
  lon: -116.56989924999999
  lat: 43.5848185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000edd3f19881245dc098f90e7ee2ca45406c26df6c73245dc060ae450bd0ca4540f06c8fde70245dc0ed9e3c2cd4ca4540895c70067f245dc025ea059fe6ca4540edd3f19881245dc098f90e7ee2ca4540
  bbox:
  - -116.57041
  - 43.584474
  - -116.569389
  - 43.585163
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000002 — Nampa Valley Grange No.131

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: medium (address/corner, merged strip footprint).

## Evidence (Section 7 read; Photos PDF viewed)

One-story front-gabled L-shaped stucco Grange hall facing east at SW corner of 5th Ave S and 2nd St, light green stucco, dark green foundation/trim, deep flared eaves with knee-brace brackets, centered paired doors with diamond windows under shed canopy on brackets, symmetrical facade windows plus gable window, north elevation two single then two triple taller windows, lower L addition at southwest, red brick chimney at roof intersection, hall interior 45 by 30 feet. Photo shows pale green hall, dark green brackets/trim, ramp on north side.

## Match decision

Candidate is a 93.6x18.8m merged strip (1756m2) 12.6m from point; hall modelled at documented scale inset toward the NRHP-point end of the strip and flagged too-big; exact inset position within merged outline is approximate.
Candidate df0a5a26-8a03-42de-8d27-177822fe2107 v2, score 27.4, dist 12.6m, area 1756.3m2, evidence ['dist 12.6m'].
Anchor = footprint ring vertex-mean (-116.56989924999999, 43.5848185), never the NRHP point [-116.56954351299999, 43.58485307600006].

## Model / stages / palette / heights

1. Massing: documented-form block 15.5x9.5m in footprint frame (u at 138.3°), offset (-19,-2) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.7, 0.79, 0.66, 1], roof [0.4, 0.4, 0.4, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stucco; eave 3.7m / total 6.6m from nomination stories/dimensions and photo proportion.

Gaps: Inset position approximate; diamond door lights and sign lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3.5/3.5/3/3.5/2 = 3.1; Verdict: HELD; Largest discrepancy: Hall inset in a 93.6m merged strip footprint; chimney grey not red brick, knee braces token.; footprintProblem: too-big

Fix: Chimney now red-brick via warm roof material; knee braces enlarged to stepped dark braces under both eaves plus canopy brackets; foundation dark (documented dark green) instead of cream; L addition shrunk/demoted. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Hall inset in 93.6m merged strip footprint (too-big cap); inset position approximate. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3.5/3.5/3/3.5/2 = 3.1
Verdict: HELD
Largest discrepancy: Hall inset in a 93.6m merged strip footprint; chimney grey not red brick, knee braces token.
footprintProblem: too-big

Final scores: 3.5/3/3/2.5/2 = 2.8
Verdict: HELD
Largest discrepancy: Hall inset in 93.6m merged strip footprint; roof turned brown vs asphalt and triple windows read as wide black strips.
footprintProblem: too-big
