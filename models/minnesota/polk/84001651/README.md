---
nrhp_ref: '84001651'
name: Hamm Brewing Company Beer Depot
state: minnesota
county: polk
city: East Grand Forks
address: 401 DeMers Ave.
gers_id: 7e87092a-203a-48ca-9fc3-ce6d20e61e22
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 7.6m score32.4'
lon: -97.02470507
lat: 47.93025635
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001651
sculpt: sculpt.py
anchor:
  lon: -97.02470507
  lat: 47.93025635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000079d8fad8934158c070c1638918f747403bab05f6984158c00f481d7810f747406c0d00b0954158c0056454be0cf74740759a6093904158c066dd9acf14f7474079d8fad8934158c070c1638918f74740
  bbox:
  - -97.024961
  - 47.9300764
  - -97.0244492
  - 47.9304363
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 1.9
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 1.5
  - 1.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 1.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 7.6m score32.4'
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001651 — Hamm Brewing Company Beer Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1907 Hamm Brewing beer depot, 50x120ft, three sections: two-story east and west sections flank central one-story section, symmetrical corner site, street facades red brick, remainder yellow brick, faces DeMers Ave backing to spur track, flat parapeted roof broken by pediment projection centered in one-story section, metal cornice over decorated frieze of raised brick panels, chimney above west two-story roof, raised brick belt courses and decorative panels, Hamm eagle logo in red sandstone in central pediment and SW corner, windows mostly glass block / two bricked over, single entries and loading doors, post-1926 single-bay garage added east side. Photo 1 viewed.

## Match decision

Chosen GERS `7e87092a-203a-48ca-9fc3-ce6d20e61e22` v2, score 32.4, dist 7.6 m,
area 704.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 32.4, dist 7.6m, area 704.4m2, margin 14.9; nearest <=25m assumptive (identity_held). Footprint 36x19.5m vs nominated 36.6x15.2m plus east garage addition explains extra depth.
Anchor = footprint ring vertex-mean (-97.02470507, 47.93025635), never the NRHP point
(-97.02464151799995, 47.93006532600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 49.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 8.6 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — polk 84001651 Hamm Brewing Company Beer Depot

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 2/1.5/1.5/2/2.5 = 1.90
Verdict: HELD
Largest discrepancy: flat parapeted roof reads as large pitched beige slabs and street-facade openings, central pediment and Hamm eagle are absent
footprintProblem: too-big

Critique: Massing/roof: two-story end sections flanking a lower centre are legible, but roof form contradicts the documented flat parapet broken only by a central pediment. Openings/bays: almost no readable glass-block/bricked windows, entries or loading doors on the rendered facades. Features: chimney present; metal cornice, decorated frieze, raised panels/belt courses (only slivers), pediment and red-sandstone eagle logo missing. Materials/color: red street brick vs yellow remainder distinction is lost in beige walls. Footprint: 36x19.5 m vs nominated 36.6x15.2 m plus east garage explains depth, but footprint is oversize for the 1907 depot and match is assumptive.
Regression/detail: belt-course slivers are complexity without readable evidence; window regularity cannot be assessed because bays are missing; signage/eagle is the identity detail and must be added; chimney present, no dormers.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
