---
nrhp_ref: '82003037'
name: Poehler, August F., House
state: minnesota
county: sibley
city: Henderson
address: 700 Main St.
gers_id: 60b0f0a3-5a10-4c76-b09a-7a27ecfe52f2
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: 850m2 merged footprint incl summer kitchen/grounds'
lon: -93.9095452
lat: 44.52836576
eave_height_m: 7.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003037
sculpt: sculpt.py
anchor:
  lon: -93.9095452
  lat: 44.52836576
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c865378e337a57c02af3a0eaa14346406ea46c91347a57c0fdf9b660a9434640e988320a387a57c0a4b4ed6aa8434640c0c7050c377a57c025da441ca14346405a58816b387a57c0b40af6baa04346409cee867e377a57c040f273e899434640cef45cf0337a57c0ab741ce49a4346400fe14ed8347a57c060200890a1434640c865378e337a57c02af3a0eaa1434640
  bbox:
  - -93.9096936
  - 44.5281344
  - -93.9093967
  - 44.5286065
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: 850m2 merged footprint incl summer
    kitchen/grounds'
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003037 — Poehler, August F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1883-84 Queen Anne by George Pass, large brick 2.5-story irregular-plan house + 1-story summer kitchen west, high gabled roofs, towering fluted chimneys, rectilinear+arched windows, half/quarter-round gable windows, angled 2-story SE bay flanked by entries, stone sills, checkerboard frieze under bracketed cornice, wraparound SE porch (photo: white-railed porch, tall chimney, kitchen wing left/west).

## Match decision

Chosen GERS `60b0f0a3-5a10-4c76-b09a-7a27ecfe52f2` v2, score 90.0, dist 0.0 m,
area 849.8 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in GERS 60b0f0a3 score90 but same point as old courthouse (duplicate NRHP point); west complex is Poehler per text (courthouse east) and photo summer-kitchen wing. Footprint 850m2/52m long is merged/oversize, so main house+kitchen modelled at documented scale inside it, footprintProblem too-big expected. Identity held.
Anchor = footprint ring vertex-mean (-93.90954520, 44.52836576), never the NRHP point [-93.90948904399994, 44.528372121000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.0×15.0 m block on footprint axes (u at 180°, front at +v, centre offset -0.0,-6), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 7.6 m / total 11.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.32, 0.25, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — sibley 82003037 Poehler, August F., House

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: signature angled two-story SE bay flanked by entries is absent and porch is front-only, not wraparound; footprint is merged/oversize
footprintProblem: too-big

Critique: High cross-gabled main block, 1-story summer kitchen, tall chimneys, arched upper windows, disc gable window and railed porch give Queen Anne massing, but irregular plan is rectangularised. Checkerboard frieze, stone sills, half/quarter-round gable windows and bay entries are missing. Footprint 850 m2 includes kitchen/grounds; 17x15 m house modelled inside it. Regression/detail: windows regular; chimneys present, no signage/dormer invention.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
