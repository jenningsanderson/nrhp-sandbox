---
nrhp_ref: 79002497
name: Booth, Edwin Robert, House
state: utah
county: juab
city: Nephi
address: 94 W. 300 South
gers_id: cabc875a-a540-455b-bbf6-de0ed1187f56
overture_version: 2
status: held
lon: -111.83768615000001
lat: 39.70386121666667
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002497
anchor:
  lon: -111.83768615000001
  lat: 39.70386121666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a968acfd9df55bc06a1261681ada43409d47c5ff9df55bc0184e886f17da4340e56f8cae9cf55bc0590f046d17da4340b0cff7ae9cf55bc0897f338c16da434045c318479bf55bc0cb40af8916da4340bc2429449bf55bc081542f641ada4340a968acfd9df55bc06a1261681ada4340
  bbox:
  - -111.8377685
  - 39.7038128
  - -111.8376017
  - 39.7039309
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 79002497 — Booth, Edwin Robert, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story brick Victorian house, decorative two-story gable-end facade (south), large octagonal first-floor bay with 3 sash windows + rusticated stone sills/lintels, balcony above bay (missing, door+sidelights to roof), tripartite attic window behind projecting round arch, imbricated/diamond shingle gable, front wooden porch, 1.5-story side section with shed dormers, cement foundation. Photos pp.1-2 viewed (south facade).

## Match decision

Nearest candidate 22.4 m, score 17.6, 164.6 m2 14.3x13.1 m; next candidates farther/larger. Accept nearest <=25 m with size convergence; identity held (point offset south).
Anchor = footprint ring vertex-mean (-111.83768615000001, 39.70386121666667), never the NRHP
point [-111.83769860299998, 39.70413344100007]. Footprint 164.6 m2, dist 22.4 m,
score 17.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.8 m. Eave 6.4/gable ridge 9.8 m from photo; Overture height 4.91 m ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: tripartite attic window under round arch enlarged, imbricated/diamond shingle gable banding, octagonal bay enlarged with stone sills/lintels, balcony door+rail over bay, side shed dormers added; footprint offset remains held/unverified. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 79002497 (juab)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 4/3/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: South gable/bay/porch are recognizable but footprint is offset/unverified and brick/shingle detail is uniform beige.
footprintProblem: unsure-match

Fix instructions: Verify match (22.4 m offset); then tripartite attic window under round arch, imbricated/diamond shingle gable, octagonal bay with stone sills/lintels, balcony door, side shed dormers.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 4/3/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: South gable/bay/balcony recognizable, but footprint offset unverified, brick/shingle detail uniform beige, and roof shows shard/wireframe artifacts.
footprintProblem: unsure-match
Regression check: REGRESSION FLAG: stage-5 added shard/wireframe roof artifacts vs stage-3, despite better attic/bay/dormer features; window rhythm regular.
