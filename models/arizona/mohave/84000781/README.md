---
nrhp_ref: '84000781'
name: Horse Valley Ranch
state: arizona
county: mohave
city: Littlefield
address: Lake Mead National Recreation Area
gers_id: 2613fe8b-3999-47b6-9571-b102033a6385
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.501904
lat: 36.11809625
eave_height_m: 2.9
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000781
sculpt: sculpt.py
anchor:
  lon: -113.501904
  lat: 36.11809625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043c879ff1f605cc051dec7d11c0f42403291d26c1e605cc0b0e600c11c0f424062156f641e605cc085eb51b81e0f4240734c16f71f605cc0f65e7cd11e0f424043c879ff1f605cc051dec7d11c0f4240
  bbox:
  - -113.501953
  - 36.118065
  - -113.501855
  - 36.118128
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000781 — Horse Valley Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

Ranch house: rectangular log cabin 21x29ft, stone fireplace/chimney, concrete hearth, long wall single door + two pairs of six-lite windows, rear similar windows no door, end wall single door + pair six-lite sash, log walls ~1ft dia chinked concrete, gable end over door wood shakes, corrugated/mineral roof. Barn-shed/privy/corral are other complex elements. Photos 1+3 viewed.

## Match decision

Chosen GERS `2613fe8b-3999-47b6-9571-b102033a6385` v4, score 30.0, dist 98.3 m,
area 57.8 m², sources Microsoft ML Buildings.
Polygon-overlap candidate 57.8m2 (8.7x6.7m) = 21x29ft=56.6m2 ranch house exactly; 31.6m2 candidate = 14x26ft barn-shed, rejected for main house. Complex flagged.
Anchor = footprint ring vertex-mean (-113.50190400, 36.11809625), never the NRHP point
(-113.50210260037966, 36.11718612964703). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.7×6.7 m block on footprint axes (u at -2.2°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): full log coursing with concrete chinking on all walls, paired six-lite windows front/rear/end, shake gable end, chimney reduced toward documented scale. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 2.9 m / total 4.4 m from form stories + photo proportion.
Palette wall [0.42, 0.34, 0.26, 1] / roof [0.5, 0.48, 0.46, 1] / accent [0.25, 0.2, 0.16, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 84000781 Horse Valley Ranch (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: stone fireplace/chimney is oversized and log-wall construction barely reads
footprintProblem: complex

## Critique
Footprint area matches 21x29 ft ranch house almost exactly and barn-shed candidate was correctly rejected; gable roof and six-lite window pairs are present. Log courses are only side bands, chinking/shake gable absent. Barn/privy/corral are other complex elements, correctly excluded.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: log coursing bands are over-dark/overpowering and obscure windows; stone chimney still oversized
footprintProblem: complex

### Critique
Footprint area matches the 21x29 ft ranch house and barn-shed rejection stands; full log coursing with chinking, paired six-lite windows and shake gable end address the prior critique in kind. In render the black bands dominate the small cabin and window legibility drops. Barn/privy/corral correctly excluded as complex elements.

### Regression / detail check
Vs stage-3: material regression in render contrast despite documented log construction; windows regular but partly obscured by bands. Gable/chimney silhouette present, chimney scale still the detail error.
