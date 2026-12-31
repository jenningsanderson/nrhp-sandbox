---
nrhp_ref: '78003218'
name: Brinkmeyer House
state: arizona
county: yavapai
city: Prescott
address: 605 W. Gurley
gers_id: a1df4f72-3576-46bd-9441-fbf5d7f8d142
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.47696297
lat: 34.54247949
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003218
sculpt: sculpt.py
anchor:
  lon: -112.47696297
  lat: 34.54247949
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c2d5a656841e5cc02580513871454140a2aa532f891e5cc0ae1ba501724541407842af3f891e5cc0fca47fee704541400d75b39a891e5cc0de5dc2fc704541406cabfead891e5cc04a0048b76f454140d878fa52891e5cc0684705a96f454140ae275f75891e5cc0fe26b9686d454140b7fc76c8831e5cc09fdc007d6c454140f88fe0a1831e5cc0c797f5076f45414040cc1429831e5cc06861aaf46e454140815f7e02831e5cc0901c9f7f714541405179854f841e5cc05bc125b671454140c2d5a656841e5cc02580513871454140
  bbox:
  - -112.4771533
  - 34.5423733
  - -112.4767462
  - 34.5425417
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003218 — Brinkmeyer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: merged footprint; house modelled at west portion, awaiting re-judge. No judge scores claimed.

## Evidence

1899 Brinkmeyer: large two-story wood-frame Shingle Style derivation, ~50ft square irregular plan, dominant steep gable roof with secondary shed/pyramidal forms, shingles+horizontal siding above first floor, local cut stone below, front porch/stair over stone retaining wall, simple classical details. Inventory text + front/side photo viewed.

## Match decision

Chosen GERS `a1df4f72-3576-46bd-9441-fbf5d7f8d142` v2, score 17.1, dist 22.9 m,
area 536.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 536.5m2 is merged row; modelled documented ~15x15m house at west portion of merged footprint (also Robinson candidate), identity_held merged. Rejected named Prescott CarCo 219m2 south as commercial neighbour.
Anchor = footprint ring vertex-mean (-112.47696297, 34.54247949), never the NRHP point [-112.47722424099999, 34.54220676400007].

## Model / stages / palette / heights

1. Massing: modelled 17×17 m block on footprint axes (u at 0°, front at +v, centre offset -8,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.72, 0.64, 0.52, 1], roof [0.42, 0.36, 0.3, 1], accent [0.22, 0.2, 0.18, 1], texture shingle — from evidence, not generic tan.

Heights eave 6.6 m / total 10.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): front porch re-centred on the modelled house (CU offset was previously ignored, detaching it), porch beam tying columns to roof, stone retaining wall at the stair foot, classical entablature band and corner pilasters, regular two-floor windows all elevations. Merged footprint identity unchanged/held.

## Judge reviews

# Judge — 78003218 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: merged row footprint; front porch/stair over stone retaining wall reads detached at side
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Steep dominant gable, shingle-over-stone banding and ~50ft square mass are apt, but secondary shed/pyramidal forms, classical details and window rhythm are sparse. Modelled at west portion of merged footprint, identity unproven.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: merged 536.5m2 row footprint for ~50ft-square house; porch/stair over retaining wall not legible in render
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Re-centred porch, beam, retaining wall, entablature/pilasters and regular two-floor windows fix stage-3 detached porch; steep dominant gable correct. Merged identity cap stands.
