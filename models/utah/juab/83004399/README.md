---
nrhp_ref: 83004399
name: Booth, Oscar M., House
state: utah
county: juab
city: Nephi
address: 395 E. 100 South
gers_id: 9a24bba6-ad84-4f54-bc72-62253a933869
overture_version: 2
status: held
lon: -111.83961715
lat: 39.708800499999995
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004399
anchor:
  lon: -111.83961715
  lat: 39.708800499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005fca6548baf55bc0b3cef8beb8da43409b86f24fbaf55bc08286a350bbda4340336abe4abef55bc0be141e34bbda4340f8ad3143bef55bc0ef5c73a2b8da43405fca6548baf55bc0b3cef8beb8da4340
  bbox:
  - -111.8397395
  - 39.7087596
  - -111.8394948
  - 39.7088414
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 83004399 — Booth, Oscar M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1893 Queen Anne 1.5-story side-hall house, octagonal stair tower SW corner with conical roof+metal cap, three gables projecting from central hipped roof with ornate fascias/bracketed returns/shingled siding/paired windows, rusticated stone sills/lintels, wrap porch beneath tower (posts removed, modelled restored), masonry walls. Photos pp.1-4 viewed (south + SE elevations, tower dome).

## Match decision

Top candidate score 39.0, 1.0 m, 180.3 m2 21x9 m incl porch; margin over next. Confident.
Anchor = footprint ring vertex-mean (-111.83961715, 39.708800499999995), never the NRHP
point [-111.83950559999994, 39.708850684000026]. Footprint 180.3 m2, dist 1.0 m,
score 39.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 5.4 m, total 8.8 m. Eave 5.4/hip top 8.2, tower cone 8.8 m from photos; Overture height 3.78 m ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: octagonal SW tower/conical cap enlarged, three bracketed shingled gables from central hip clarified, wrap porch posts/rail enlarged, paired windows denser, masonry tone; porch-inclusive footprint proportions noted. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 83004399 (juab)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/2/3/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Footprint elongation stretches the compact Queen Anne; tower dome, three gables and wrap porch are present but openings/materials are sparse/beige.
footprintProblem: none

Fix instructions: Check porch-inclusive footprint proportions, enlarge octagonal SW tower/conical cap, three bracketed shingled gables from central hip, wrap porch posts, paired windows, masonry tone.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Porch-inclusive footprint elongation stretches the compact Queen Anne; octagonal tower/conical cap present but three gables and wrap porch are weak, masonry beige.
footprintProblem: none
Regression check: Improved vs stage-3 (tower cap, paired windows, darker glass); no new irregular openings.
