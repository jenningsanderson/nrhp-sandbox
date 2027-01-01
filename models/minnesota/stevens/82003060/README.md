---
nrhp_ref: '82003060'
name: Stanton, Lewis H., House
state: minnesota
county: stevens
city: Morris
address: 907 Park St.
gers_id: 8942e95b-27e2-4ee5-ae97-ec3430cb977f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.923947
lat: 45.58700448
eave_height_m: 6.8
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003060
sculpt: sculpt.py
anchor:
  lon: -95.923947
  lat: 45.58700448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e35a481b22fb57c00648348122cb4640bff7922122fb57c08aea083b20cb46401316cbe31ffb57c0d2b0732e20cb4640fcbcf3d51ffb57c0a0a4654925cb464077bb5e9a22fb57c0171d7f5825cb46405f79909e22fb57c0d6613bce23cb46405310f23023fb57c0296096d123cb4640a70e4d3423fb57c01885138722cb4640e35a481b22fb57c00648348122cb4640
  bbox:
  - -95.9240237
  - 45.5869196
  - -95.9238181
  - 45.5870772
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003060 — Stanton, Lewis H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1881 two-story frame Stick Style house, polychromed detailing, irregular gable roof, broad exterior chimneys on north, south and west facades, three-story tower with pyramidal roof at northeast corner, south facade two-story window bay with angled windows ground level, east facade one-story window bay, double-hung 16/1 windows many upper panes pastel stained glass, painting emphasizes stick framing around clapboard. Name 'The Chimneys'.

## Match decision

Chosen GERS `8942e95b-27e2-4ee5-ae97-ec3430cb977f` v2, score 35.1, dist 4.9 m,
area 220.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 35.1, dist 4.9m, area 220.9m2, margin 14.4; main block plus west wing footprint fits house plan. Identity confident.
Anchor = footprint ring vertex-mean (-95.92394700, 45.58700448), never the NRHP point
(-95.92388172699998, 45.58711985600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 0.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.8 m / total 12.2 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — stevens 82003060 Stanton, Lewis H., House

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 2.5/2/2/2.5/3.5 = 2.50
Verdict: HELD
Largest discrepancy: three-story northeast tower with pyramidal roof and polychromed Stick Style gable/stickwork are not readable
footprintProblem: none

Critique: Massing/roof: irregular gabled two-story frame mass is present but roof planes merge into a hip-like cap and the tower is reduced to a small rear pyramid. Openings/bays: 16/1 double-hung windows are sparse; south two-story angled bay and east one-story bay do not read. Features: three broad exterior chimneys are the clear win; stick framing, polychromy and pastel stained-glass upper panes are absent. Materials/color: pale frame with brown trim hints at the palette but clapboard/stick contrast is lost. Footprint: main block plus west wing, score 35.1 at 4.9 m, fits the house plan.
Regression/detail: windows regular in shape but far too sparse; tower silhouette must be restored (pyramidal roof, not a spire/statue); chimneys correct in count, no signage/dormers documented.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
