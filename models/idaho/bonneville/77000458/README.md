---
nrhp_ref: '77000458'
name: Trinity Methodist Church
state: idaho
county: bonneville
city: Idaho Falls
address: 237 N. Water Ave.
gers_id: 7c29881b-5003-4796-8e8e-798a69f2e0d1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.037668475
lat: 43.490263238
eave_height_m: 8.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000458
sculpt: sculpt.py
anchor:
  lon: -112.037668475
  lat: 43.490263238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000013db38bd66025cc011ba956fc7be4540d671fc5069025cc0a5fd6a69c9be45402d211ff46c025cc0bc783f6ebfbe45404c6e14596b025cc02216d632bebe454046c549ab6b025cc052860552bdbe45405a70f55267025cc00c70e6fcb9be45409175824765025cc062a30799bfbe45409be61da768025cc01a19e42ec2be454013db38bd66025cc011ba956fc7be4540
  bbox:
  - -112.0379
  - 43.4900509
  - -112.0374316
  - 43.4905216
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000458 — Trinity Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Massive rusticated-stone Tudor-Gothic church 1916-17, local stone quarried north of Heise, no steeples, flattened arches over large stained-glass windows with tracery, short towers/clerestory/side aisles symmetrically placed, Sunday-school wing north (1948, matching stone), octagonal tower SW corner, stone buttresses/pilasters, decorative Gothic panels in towers/above entrance, stone Celtic cross in gable (cross modelled, not statue/spire), stained-glass front/clerestory/aisle windows. Photo front/side.

## Match decision

Chosen candidate 0 score 111.8 dist 0 point-in-footprint name 'Trinity United Methodist Church' area 968m2 merged sanctuary+1948 wing, modelled nave+towers+wing within extents. No duplicate GERS.
Anchor = footprint ring vertex-mean (-112.037668475, 43.490263238), never the NRHP point
(-112.03765893899998, 43.49011794100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 62°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 13.5 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.5, 0.42, 1], roof [0.36, 0.33, 0.3, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture ashlar.
Gaps: Tracery simplified to plain dark Gothic lights; octagonal tower as cylinder; wing extent from footprint. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.20, footprint fit 3, footprintProblem too-big (merged recorded as too-big where applicable; cap stands, quality improved only). Clerestory lancets, side-aisle buttresses with caps, front tracery, tower Gothic panels, octagonal-tower light, Sunday-school wing openings all sides. Merged footprint recorded as too-big; cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Short towers, octagonal SW tower and large front window read, but clerestory/side-aisle buttresses, tracery and Gothic panels are absent and the Sunday-school wing is a blank-roofed block; 968 m2 footprint merges sanctuary and 1948 wing, capping fit.
footprintProblem: merged

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Towers, clerestory, buttresses, tracery and wing openings improved, but uniform stone and the merged sanctuary-plus-wing footprint cap the verdict.
footprintProblem: too-big
