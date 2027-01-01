---
nrhp_ref: '82002384'
name: Berrien County Jail
state: georgia
county: berrien
city: Nashville
address: N. Jefferson St.
gers_id: e58a1b25-35be-4348-b0e5-ab04ebce9fbe
overture_version: 2
status: finished
held_reason: null
lon: -83.2489748
lat: 31.20795102
eave_height_m: 8.3
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002384
sculpt: sculpt.py
anchor:
  lon: -83.2489748
  lat: 31.20795102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9c06735eecf54c0da0418963f353f40d3fa5b02f0cf54c0b03db32440353f40c1029832f0cf54c0725298f738353f40c8c8a365eecf54c0c598aa6a38353f40d9c06735eecf54c0da0418963f353f40
  bbox:
  - -83.2490355
  - 31.2078921
  - -83.2489141
  - 31.20801
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002384 — Berrien County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/2.5/3/3.5/4 = 3.2 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1903 Romanesque jail (Photo 1, front/west, viewed): two stories on brick pillars, low hipped roof with two small gabled dormers, southwest square tower with concave pyramidal metal-shingled cap and light brick-patterned metal siding, pilasters, brackets, corbeled cornice, sill string course, segmental-arch lintels, 2/2 sash below and barred windows above, one-story encircling portico from the southwest corner.

## Match decision

Chosen GERS e58a1b25-35be-4348-b0e5-ab04ebce9fbe v2, score 64.4, dist 0.6 m, area 127.6 m², exact name 'Berrien County Jail', OpenStreetMap + Microsoft ML, margin 43.8. Identity confidence high. No duplicate GERS.
Anchor = footprint ring vertex-mean (-83.2489748, 31.20795102), never the NRHP point
(-83.24891406199998, 31.207936671000027).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.52×12.15 m frame (u at -5.1°), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, vents/signs as documented; lettering not modelled.
5. Fix (judge largest): upper windows rebuilt as tall narrow barred jail windows (0.65×3.2 m, 4.7–7.9 m, trim bars; 5 front / 4 west / 3 east / 3 rear, was 4/3/2/2 short), encircling portico east return added (deck/roof/columns, text + Photo 3), main hip lowered 10.4→9.9 m, tower cap steepened/narrowed to 14.2 m, tower pilasters added.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: Concave tower cap approximated as steep pyramid; iron bars as trim strips; dormer faces inferred front/rear.
Mapillary not used — NPS text/photos were sufficient (Baker courthouse: NPS photos
not digitized, front checked against cached Wikimedia Commons photo).

## Judge reviews

Judge: j-ga8a (separate agent 4d8c10e9-246d-4a11-9f6c-244977e9944b, not sculptor). Evidence: nomination Section 7 text + cached Photos/montage in cache-ga8a (80004443: NPS photos not digitized, cached Wikimedia front photo) vs candidate.gltf render (pipeline/render_gltf_png.py) and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2.5/3/3.5/4 = 3.2
Verdict: HELD
Largest discrepancy: upper windows are too few and too short versus the tall narrow barred jail windows dominating Photos 1-2, and the encircling portico's east return (text and Photo 3) is missing.
footprintProblem: none

Critique: Rectangular two-story brick block, southwest square tower with light metal siding, low-ish hip roof, two gabled dormers, corbeled cornice, sill string course, brackets and south/west portico are recognisable. Hip is still too tall/steep and tower cap is a broad plain pyramid rather than concave and steep; tower pilasters and iron bars absent. Handmade unpainted brick palette and dark roof are right. Exact-name match score 64.4/dist 0.6m, footprint fit strong; portico projecting beyond footprint is documented.
Regression/detail check: openings regular but under-counted/short (detail regression vs photo rhythm); dormers present and small, no clock invented (correct: clocks not furnished), tower silhouette cap too broad. Fix windows/portico before pass.

Final re-judge (stage-5): rj-ga8a (separate agent 41118e78-4e9e-4b76-a476-790d8516de42, not sculptor, not stage-3 judge). Evidence: nomination Section 7 text + Photos PDF viewed (cache-ga8a not found on disk; NPS Text/Photos PDFs re-fetched sequentially cache-first to /tmp/rj-ga8a/cache; 80004443 NPS photos not digitized, text-only, front per README's cached-Wikimedia description not re-viewed) vs candidate.gltf (=rounds/stage-5.gltf, byte-identical) render via pipeline/render_gltf_png.py, stage-3 render for regression, and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3/3.5/3.5/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: southwest tower cap is still a dark plain steep pyramid versus the concave, light metal-shingled cap in Photos 1-2, and dormer faces are inferred front/rear.
footprintProblem: none

Critique: Stage-5 fix lands: upper windows rebuilt tall/narrow/barred (5 front/4 west/3 east/3 rear) dominating as in Photos 1-2, encircling portico east return added (text + Photo 3), main hip lowered, tower pilasters added. Rectangular two-story handmade-brick block, corbeled cornice, sill string course, brackets, two gabled dormers recognisable; no clock invented (correct). Exact-name match score 64.4/dist 0.6m, footprint fit strong; portico beyond footprint documented.
Regression/detail check: openings regular and now correctly counted/tall stage-3->5, portico complete, no signage invention; remaining detail error is tower-cap concavity/colour only.
