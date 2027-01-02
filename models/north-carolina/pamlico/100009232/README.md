---
nrhp_ref: '100009232'
name: Holt's Chapel School
state: north-carolina
county: pamlico
city: Oriental
address: 136 Janiero Rd.
gers_id: 7ea80d70-8dea-4a47-ac56-6acf853b6e0a
overture_version: 1
status: finished
held_reason: null
lon: -76.75276107500001
lat: 35.03676046666667
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009232
sculpt: sculpt.py
anchor:
  lon: -76.75276107500001
  lat: 35.03676046666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006054f76d2d3053c03d8a2947b784414030d05a762d3053c04832ab77b8844140715d8cdc2e3053c0d7be805eb884414012f92ea52e3053c08e870849b08441404e8de1fb2c3053c07c783b67b084414013e85d062d3053c058f844e8b184414084d151b32c3053c0693524eeb1844140e90c8cbc2c3053c045871b4bb3844140e3ab787e2c3053c0c2042450b384414042e2c3912c3053c0ea1b3d23b684414013d154f42c3053c0441f871cb6844140e34cb8fc2c3053c07946b64eb78441406054f76d2d3053c03d8a2947b7844140
  bbox:
  - -76.7528602
  - 35.0366298
  - -76.7527157
  - 35.0368795
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 77ab2823-cb50-4bfe-b96d-a422043dae6e ncA
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009232 — Holt's Chapel School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared files are 2.0K PNG placeholders, not digitized PDFs. Substitute NC HPO nomination PM0460 Section 7 read in full via web (photos captioned facade facing west / rear, not viewed as images): 1922 one-story three-teacher Rosenwald school, weatherboard, main block three classrooms side-by-side under hipped roof, front-gabled industrial classroom projecting from center of east facade flanked by two smaller cloakroom projections, two inset front porches sheltered by hip overhang with wooden stairs to double-leaf paneled doors, brick-pier open foundation, three brick flues through new standing-seam metal roof, overhanging eaves with rafter tails, seventeen 2/2 double-hung sash spanning entire rear (west) elevation, facade 3 windows industrial + 1 per cloakroom, side elevations windowless. White paint from secondary account; footprint partitions main/projections approximated from outline steps.

## Match decision

Chosen GERS `7ea80d70-8dea-4a47-ac56-6acf853b6e0a` v1, score 90.0, dist 0.0 m,
area 291.4 m², sources OpenStreetMap. score 90.0 point-in-footprint, dist 0.0m, area 291.4m2, sole candidate (no margin rival). Identity strong, not identity_held.
Anchor = footprint ring vertex-mean (-76.75276107500001, 35.03676046666667), never the NRHP point (-76.75280299999997, 35.03676200000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 2.5°), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7 / substitute text.
3. Refinement: cornice/bands, porch/dock/steps, chimneys/flues as documented; ornament simplified.

Eave 3.7m, hip ridge 6.4m inferred one-story + hipped roof on brick piers; no Overture height. Palette wall [0.92, 0.9, 0.84, 1], roof [0.55, 0.58, 0.6, 1], accent [0.2, 0.24, 0.28, 1], texture wood.
Gaps/inference flagged above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — pamlico/100009232

Scores: 4/4/3.5/3.5/4.5 = 3.9
Verdict: PASS
Largest discrepancy: inset porches lack posts/railings and cloakroom/industrial partition and shed roofs are approximated from footprint steps
footprintProblem: none

Massing/roof: one-storey hipped main block, front-gabled industrial projection and smaller cloakroom projections read clearly in render. Openings/bays: seventeen rear sash, three industrial windows, one per cloakroom and windowless sides follow text exactly; porch double doors present. Features: brick-pier foundation, steps and three roof flues present; rafter tails only a band, porch structure minimal. Materials/color: white weatherboard (secondary account) and light standing-seam metal roof plausible. Footprint fit: sole point-in-footprint candidate, score 90, 291.4m2; internal partitions approximated but outline steps support projections.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: seventeen rear windows regular and evenly spaced; silhouette is hip plus centre front gable, three chimneys/flues, no dormers or signage invented.
