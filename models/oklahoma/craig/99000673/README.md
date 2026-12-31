---
nrhp_ref: '99000673'
name: First Methodist-Episcopal Church, South
state: oklahoma
county: craig
city: Vinita
address: 314 W. Candian Ave.
gers_id: 9a5e0428-08a5-487a-8321-ef473773f86d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.15823035
lat: 36.63833912
eave_height_m: 11.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000673
sculpt: sculpt.py
anchor:
  lon: -95.15823035
  lat: 36.63833912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000001ed2b9ec21ca57c00230f9fab55142401829ef3e22ca57c092a86109b55142407d30dfb023ca57c029f0a9f7af514240cd107d2d1eca57c0e4f32feeab51424068098dbb1cca57c05840fc57b151424025c6d74320ca57c0330285d5b35142402b6fa2f11fca57c0743392f3b4514240080f89311fca57c02db5de6fb4514240a30799bf1dca57c0364bb846ba5142401316cbe31fca57c0d0db33a6bb514240197442e820ca57c03d1460b3b751424066225b4c22ca57c072b15879b8514240dc24abc722ca57c01a5822abb65142401ed2b9ec21ca57c00230f9fab5514240
  bbox:
  - -95.1584284
  - 36.6380594
  - -95.1580037
  - 36.6385391
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000673 — First Methodist-Episcopal Church, South

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): tall parapet concealing pyramid, front pediment, recess strips/enlarged Ionic columns, six dark stained windows, flanking doors/label molds/balustrades, dentil cornice/water table; addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

1920-22 Classical Revival church, brown brick/gray granite, 57x98ft original, 2.5 stories, tall parapet + east pediment concealing low pyramidal shingle roof, recessed central portico bay with four Ionic engaged stone columns + six small stained-glass windows, flanking doorways with stone label molds/steps/balustrades, wide cornice/frieze, stone water table, 'FIRST METHODIST CHURCH' panel (lettering not modelled), 1956 two-story education wing north. Photo 1 viewed.

## Match decision

Chosen 9a5e0428 score90 point-in area1012.5m2 L footprint = original block (u-14..16, v-23.2..-5, ~30x18m vs 98x57ft) + education wing (u8..24, v-5..22); wing modelled lower/plain, original is the modelled building.
Chosen GERS `9a5e0428-08a5-487a-8321-ef473773f86d` v2, score 90.0, dist 0.0 m,
area 1012.5 m², Overture height 5.295953750610352, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-95.15823035, 36.63833912), never the NRHP point
(-95.15819740199998, 36.63824258400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -14.0..16.0 m at -25°, v -23.2..-5.0 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): tall parapet concealing pyramid, front pediment, recess strips/enlarged Ionic columns, six dark stained windows, flanking doors/label molds/balustrades, dentil cornice/water table.

Heights eave 11.0 m / total 13.0 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 99000673 First Methodist-Episcopal Church, South
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: recessed portico with four Ionic engaged columns, pediment and six stained-glass windows do not read; pyramidal roof is exposed rather than concealed by tall parapet/pediment.
footprintProblem: complex
Critique: Original 57x98 ft block plus lower 1956 education wing in L footprint is right in plan; brown brick/granite palette coded, cornice/water table thin, flanking doorways/steps/balustrades weak in render.
Regression/detail check: Openings regular where visible; no spire (correct), lettering panel absent as documented.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: portico/pediment/stained glass now read and pyramid concealed; complex footprint, mean below pass bar.
footprintProblem: complex
