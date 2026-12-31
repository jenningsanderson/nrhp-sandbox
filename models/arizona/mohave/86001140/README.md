---
nrhp_ref: '86001140'
name: Gates, J. M., House
state: arizona
county: mohave
city: Kingman
address: 714 E. Oak St.
gers_id: 6e521da6-76f6-450e-9772-0a0bb3ed2e7e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0472109
lat: 35.18944648
eave_height_m: 3.9
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001140
sculpt: sculpt.py
anchor:
  lon: -114.0472109
  lat: 35.18944648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dfe57d7706835cc079aeefc341984140a9424d3e07835cc087ca75093d9841407521567f04835cc09464c2d43b98414069ec01a903835cc00e5a59ec40984140809bc58b05835cc091f0bdbf41984140c2734a9b05835cc09d9e776341984140dfe57d7706835cc079aeefc341984140
  bbox:
  - -114.0473171
  - 35.1893259
  - -114.0470984
  - 35.189507
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001140 — Gates, J. M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1915 Bungalow wood house 50x25ft 1 story clapboard, medium gable asphalt shingles open carved rafter ends, 1/1 double-hung discrete, corner entry steps up covered shed roof open eave, west porch house roof extends over, enclosed north porch. Form read; photo render truncated, form description used.

## Match decision

Chosen GERS `6e521da6-76f6-450e-9772-0a0bb3ed2e7e` v4, score 29.2, dist 10.8 m,
area 274.5 m², sources Microsoft ML Buildings.
Ambiguous: chosen 274.5m2 dist10.8m NW of point (Kingman offset pattern, cf Brown/Carr north-side Oak St) score29.2 assumptive identity_held; rivals 84.5m2 south across street and 95.3m2 east rejected on position despite closer area to 50x25ft. Footprint likely merged/too-big, flagged.
Anchor = footprint ring vertex-mean (-114.04721090, 35.18944648), never the NRHP point
(-114.04702104999996, 35.189341349000074). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×15.8 m block on footprint axes (u at 74.9°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): 50x25ft core modelled at documented size, merged remainder lowered as enclosed north porch/addition, corner entry with shed cover and steps, carved rafter ends, 1/1 rhythm on core walls. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 3.9 m / total 6.3 m from form stories + photo proportion.
Palette wall [0.78, 0.74, 0.66, 1] / roof [0.46, 0.43, 0.4, 1] / accent [0.34, 0.29, 0.24, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001140 Gates, J. M., House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 274.5 m2 footprint is more than double documented 50x25 ft house
footprintProblem: merged

## Critique
Generic one-story gable bungalow with corner/west porch; corner entry, shed-roof cover, enclosed north porch and carved rafter ends barely read. Rivals closer in area were rejected on position, so footprint is likely merged/too-big and identity held. Photo truncated; form-based.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 274.5 m2 merged footprint is more than double the documented 50x25 ft house; lowered remainder renders as an open-top tray
footprintProblem: merged

### Critique
50x25 ft core at documented size, corner entry with shed cover/steps, carved rafter ends and 1/1 rhythm on core walls improve the bungalow, but the merged remainder as enclosed north porch/addition is far too large and its shed roof does not close the volume in render. Rivals closer in area were rejected on position, so identity/footprint stay held. Photo truncated, form-based.

### Regression / detail check
Vs stage-3: core openings regular; open-tray addition is a massing regression. Corner-entry/porch silhouette present in kind, no invented detail.
