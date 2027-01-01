---
nrhp_ref: '88001370'
name: Enid Armory
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 6a360656-98a4-4265-b7b5-7ff28e5ab67d
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; merged footprint, identity_held
lon: -97.86895261764705
lat: 36.400670756862745
eave_height_m: 9.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001370
sculpt: sculpt.py
anchor:
  lon: -97.86895261764705
  lat: 36.400670756862745
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000034000000c3a51941997758c02cc13d2a5933424034cef0b09a7758c09701672959334240c98dc7b19a7758c0d007701f5e3342409d1617a29e7758c0a688c21d5e334240d3b6aba19e7758c0fba6fadf5b3342407338a91e9f7758c0fba6fadf5b334240a9d83d1e9f7758c0c6b3154559334240cc214ecc9f7758c0c6b3154559334240cc214ecc9f7758c0ae2990d959334240830df4f5a17758c0ae2990d959334240830df4f5a17758c079baa93759334240ee02ca4ba37758c079baa93759334240b862354ca37758c0ffca4a93523342408b941c669e7758c0d64b9d91523342408b941c669e7758c0c58abf925033424083ae3374a27758c0c58abf92503342404e0e9f74a27758c0f9bce2a94733424048c49448a27758c0f9bce2a947334240b304be47a27758c08fb0034246334240b3a899ffa17758c02370da4246334240954ad3fba17758c0740b5d89403342406d4d5f749e7758c086483c8f403342400e2e1d739e7758c0047058bf3e3342402d25cb49a87758c039f9e3ac3e33424045679945a87758c0e96e8dbe3833424061b6aee29e7758c0b3e501d1383342404458e8de9e7758c0e090fc7733334240ebe7a8fe9c7758c0c84e2e7c333342404a07ebff9c7758c0a386808d35334240935dc4d29b7758c062c504903533424069de16d19b7758c0b00c608033334240a516a5df997758c0030bbb8333334240c3746be3997758c0c522e1d6383342401d058882997758c0ddc0d31a3933424046562360997758c050ea8145343342404e98309a957758c01b33e433343342409675a49f957758c007e45cd438334240489341a4957758c0b0fb33283f334240b106de7f9a7758c04bc0f91e3f334240102620819a7758c0d341a89c40334240ac38d55a987758c0264003a0403342405f56725f987758c09aa03ce246334240822c55b3987758c005e165e1463342406aea86b7987758c02b14e97e4e334240227a08999a7758c06dd5647c4e334240e1b88c9b9a7758c041e8ead852334240a70ea8ed957758c0e7e4a0df52334240fb0c03f1957758c05ba1fe6959334240d0420246977758c03222516859334240d0420246977758c091e2d2e7593342408e058541997758c0676325e659334240c3a51941997758c02cc13d2a59334240
  bbox:
  - -97.8696465
  - 36.4000082
  - -97.868506
  - 36.4013099
footprint_problem: merged
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; merged footprint, identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001370 — Enid Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1936 WPA armory, documented 246x175ft red brick, flat parapet roof, central drill floor with 1-2 story cube units, brick-pier entries, metal windows on concrete sills, garage doors on sides. Photos viewed (front NW, side W).

## Match decision

Chosen GERS `6a360656-98a4-4265-b7b5-7ff28e5ab67d` v3, score 11.4, dist 28.6 m,
area 7954.9 m², sources OpenStreetMap, Microsoft ML Buildings. candidate 28.6m score 11.4, 7955m2 merged fairgrounds-scale polygon; modelled documented 75x53m armory in west portion, footprint_problem merged, identity_held.
Anchor = footprint ring vertex-mean (-97.86895261764705, 36.400670756862745), never the NRHP point [-97.86990267599998, 36.40050516500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("merged fairgrounds-scale footprint, armory subset only; windows detached/offset in render") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 9.0 m / total 10.0 m from nomination form and photo
proportion. Wall [0.55, 0.27, 0.2, 1], roof [0.45, 0.43, 0.41, 1], accent [0.8, 0.76, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 88001370 Enid Armory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: merged fairgrounds-scale footprint, armory subset only; windows detached/offset in render
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1936 WPA armory, documented 246x175ft red brick, flat parapet roof, central drill floor with 1-2 story cube units, brick-pier entries, metal windows on concrete sills, garage doors on sides. Photos viewed (front NW, side W). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 11.4, dist 28.6 m, area 7954.9 m², sources OpenStreetMap, Microsoft ML Buildings. candidate 28.6m score 11.4, 7955m2 merged fairgrounds-scale polygon; modelled documented 75x53m armory in west portion, footprint_problem merged, identity_held. Anchor = footprint ring vertex-mean (-97.8689526176 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/2/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged fairgrounds-scale footprint, armory subset only; windows detached/offset in render
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
