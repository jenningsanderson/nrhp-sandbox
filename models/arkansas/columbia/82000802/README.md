---
nrhp_ref: '82000802'
name: Columbia County Jail
state: arkansas
county: columbia
city: Magnolia
address: Calhoun & Jefferson Sts.
gers_id: 466ae57b-2ce2-4e65-81f7-1651b0e2238c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.24165077
lat: 33.26565107
eave_height_m: 7.4
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000802
sculpt: sculpt.py
anchor:
  lon: -93.24165077
  lat: 33.26565107
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000088c0ecf9754f57c06cd097defea1404088c0ecf9754f57c077d43d5700a24040177bd404764f57c077d43d5700a24040177bd404764f57c0c393275a03a240409eae939f794f57c0c393275a03a240409eae939f794f57c06cd097defea1404088c0ecf9754f57c06cd097defea14040
  bbox:
  - -93.2417983
  - 33.2655905
  - -93.2415757
  - 33.2657273
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000802 — Columbia County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

c.1920 Columbia County Jail (Thompson & Harding), Second Renaissance Revival: light cream brick, simple cubic two-storey massing, low hipped terra-cotta roof, east portico arcade of slender stone columns supporting three round arches, symmetrically arranged casement windows, carved stone cartouche/shell ornaments above second-storey windows, stone stringcourse, gargoyles at portico corners, decorative metal lanterns at building corners. Section 7 + embedded east photo viewed. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Nearest candidate 10.7m, score 29.3, area 310.9m2, 20.7x15.2m cubic plan fits two-storey jail; 12.2m 904.7m2 long N-S neighbour rejected as wrong size/form. Assumptive nearest <=25m at Calhoun/Jefferson corner; identity_held.
Chosen GERS `466ae57b-2ce2-4e65-81f7-1651b0e2238c` v4, area 310.9 m².
Anchor = footprint ring vertex-mean (-93.24165077, 33.26565107), never the NRHP point
(-93.24174614499998, 33.265493683000045). Frame u at 0°, 20.7×15.1 m footprint bbox
(centre offset u-3.37/v0.87 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 7.4 m / total 9.1 m from storey count and photo
proportion. Palette wall [0.82, 0.74, 0.6, 1] roof [0.62, 0.35, 0.24, 1] accent [0.18, 0.22, 0.28, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 82000802 Columbia County Jail

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: east arcade arches/windows float on the bbox east plane ahead of the columns/wall; gargoyles absent and side bay counts are inferred
footprintProblem: none

Identity: identity_held: assumptive nearest 10.7 m, long neighbour rejected on size/form, 466ae57b-2ce2-4e65-81f7-1651b0e2238c.

Critique: Cubic two-storey cream-brick massing, low hipped terracotta roof, slender-column east portico, stringcourse band, cartouche blocks and corner lantern blocks match the east photo/Section 7. Windows are symmetrically regular. Regression/detail: no invented dormers/signage; silhouette correctly low-hipped.
