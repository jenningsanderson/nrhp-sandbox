---
nrhp_ref: 04001186
name: Ocilla Public School
state: georgia
county: irwin
city: Ocilla
address: 4th and Alder Sts.
gers_id: 2e7ec3d1-3673-49e1-98fd-614cfac70f88
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.2537584
lat: 31.5949216
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001186
sculpt: sculpt.py
anchor:
  lon: -83.2537584
  lat: 31.5949216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000007b64ab038d054c036069d103a983f406c95607138d054c034f5ba4560983f40a6457d923bd054c0b7d3d68860983f40882cd2c43bd054c04e7ff62345983f401651137d3ed054c030664b5645983f401c28f04e3ed054c099ba2bbb60983f409d9e776341d054c01c9947fe60983f405001309e41d054c02d793c2d3f983f4003b2d7bb3fd054c04b92e7fa3e983f40d32d3bc43fd054c03bc3d4963a983f4007b64ab038d054c036069d103a983f40
  bbox:
  - -83.254005
  - 31.594636
  - -83.253445
  - 31.59523
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001186 — Ocilla Public School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1934-36 Ocilla Public School: one-story U-shaped Colonial Revival, stucco with brick quoins, three-part facade dominated by auditorium with metal side-gable roof, ornate arched entrances/windows, smaller side-gable entrance pavilions to classroom wings with banks of sash, courtyard open north later closed c.1960 by International Style cafeteria/classroom building (flat roofs, breezeways). Photos 1-2 viewed. U wings modelled; c.1960 north block simplified as low link.

## Match decision

Score90 point-in-footprint area2532 U-shaped outline. Chosen GERS `2e7ec3d1-3673-49e1-98fd-614cfac70f88` v2, score 90.0,
dist 0.0 m, area 2532.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-83.25375840, 31.59492160), never the NRHP point
(-83.25362912899999, 31.59470371100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-25, 25, -20, 20) (u0,u1,v0,v1) on footprint axes
   (u at 88.7°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): banks of larger sash (3 m rhythm, both faces of both classroom wings), tall arched auditorium windows and a wide arched central entrance, enlarged side-gable entrance pavilions with arched doors and stacked brick quoins.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 4.6 m / total 8.4 m from nomination form and
photo proportion. Palette wall [0.86, 0.82, 0.72, 1] roof [0.55, 0.57, 0.58, 1] accent [0.5, 0.28, 0.2, 1],
texture stucco. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/irwin/04001186

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: banks of sash on the classroom wings and ornate arched entrances/windows of the three-part auditorium facade are tiny/sparse, so the Colonial Revival facade does not read
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photos 1-2 viewed. One-story U-plan around a courtyard, taller metal side-gable auditorium, smaller entrance pavilions and low c.1960 north link are legible in massing; stucco with brick quoins (corner strips only) and metal roof palette plausible. International Style cafeteria/classroom block (interlocking rectangles, flat roofs, breezeways, stepped terrain) is simplified to a low link, as flagged. Footprint score 90, point-in-footprint, 2532 m2 U outline broadly followed. Regression/detail: arched openings irregular and undersized; quoin/pavilion detail weak.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: U-plan classroom wings/auditorium read in massing but banks of sash and ornate arched auditorium entrances/windows remain small/sparse, so the Colonial Revival facade does not fully read; c.1960 block simplified to a low link
footprintProblem: none

Section 7 + photos 1-2: one-story U-plan courtyard, taller side-gable auditorium, entrance pavilions, arched openings and brick quoins improved over stage 3. Stucco/metal-roof palette plausible. Regression/detail: sash rhythm more regular on wings; arched openings still undersized and International Style cafeteria/classroom complexity simplified as flagged.
