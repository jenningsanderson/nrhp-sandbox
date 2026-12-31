---
nrhp_ref: 72000111
name: St. Gaudens, Louis, House and Studio
state: new-hampshire
county: sullivan
city: Cornish
address: Dingleton Hill and Whitten Rds.
gers_id: f420b245-718c-4337-a63c-c46f8938b599
overture_version: 4
status: held
lon: -72.34717523
lat: 43.50008849
eave_height_m: 5.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000111
sculpt: sculpt.py
anchor:
  lon: -72.34717523
  lat: 43.50008849
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e42abb05371652c034ab2d2b03c04540f0935973361652c0642fca2203c045404f9c9262361652c01572a59e05c04540313894eb371652c033e774b405c04540fbae08fe371652c05efcc80803c04540a737482d391652c0fef38f1903c04540ad534035391652c08206f6f301c04540719417f4391652c011c1ddfe01c045400c70e6fc391652c07d6363b900c04540e441c417371652c06bf8718f00c04540e42abb05371652c034ab2d2b03c04540
  bbox:
  - -72.3472893
  - 43.5000171
  - -72.3470694
  - 43.5001741
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-0): assumptive nearest-footprint identity
  in merged L outline unproven; documented dormers (four south lower gambrel, one
  north) not restored (JUDGE)'
footprint_problem: unsure-match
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
    noted, iteration continues; identity_held (sullivan-0): assumptive nearest-footprint
    identity in merged L outline unproven; documented dormers (four south lower gambrel,
    one north) not restored (JUDGE)'
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000111 — St. Gaudens, Louis, House and Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
Aspet house: originally 42x32ft 5x2 bays, re-erected 34x32ft, gambrel roof, two ridge chimneys, porch added center west side in shortening, dormers in lower gambrel, 1904 1.5-story rear (east) addition maintaining gambrel. Photo: white clapboard gambrel gable front, shuttered multi-pane windows, full porch with square columns + rail, long side receding.

## Match decision
assumptive identity_held: nearest 18.9m score21.1 area168.3m2 irregular L (house+addition merged, 17.8x17.4 bbox); no name/address in footprint, next candidate 233m rejected. Chosen GERS `f420b245-718c-4337-a63c-c46f8938b599` v4, score 21.1, dist 18.9 m, area 168.3 m2, sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.34717523, 43.50008849), never the NRHP point (-72.34704613699995, 43.50034191900005).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at 0 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 5.8 m / total 9.4 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.
5. Fix (stage-5, judge HELD 3.20): 1904 rear addition made gambrel-roofed like main Aspet block; dormers added on both gambrel slopes of main block and addition; front shutters added; window regularity checked.
6. Fix (stage-6, re-judge HELD 3.40): dormer proliferation removed — one dormer per main gambrel slope (nomination mentions dormers; photo slope plain), addition dormers deleted; shutters added on long sides to match shuttered facade. Assumptive merged-L identity remains held/unproven.

## Judge reviews

# Judge review — 72000111 St. Gaudens, Louis, House and Studio
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Make the 1904 rear addition gambrel-roofed like the main Aspet block instead of a plain gable, and add shutters/dormers on both gambrel slopes.
footprintProblem: merged

Main block proportions (about 10x10 m) fit the re-erected 34x32 ft house; gambrel approximation, two ridge chimneys and full columned porch read well vs photo.
Rear addition roof form contradicts 'maintaining gambrel'; dormers appear on one slope only, nomination/photo show dormers in the lower gambrel more broadly.
Front openings are sparse (door + two bays) against the shuttered multi-pane facade; no shutters modelled.
Assumptive nearest-footprint identity in a merged L outline remains unproven; next candidate far away helps but does not confirm.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Dormer proliferation (three per main slope plus addition dormers) is not evidenced by the photo's plain receding slope, and assumptive merged-L identity remains unproven.
footprintProblem: merged
Rear addition is now gambrel-roofed like the main Aspet block and front shutters were added, addressing the prior largest discrepancy.
Window regularity is kept, but added dormers risk complexity without evidence (regression check) and front openings remain sparse vs shuttered multi-pane facade.
Improvement from prior mean 3.20, still below pass bar.

## Re-judge after stage 6
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Restore documented dormers — four on the south lower gambrel pitch and one on the north — instead of one per slope; assumptive merged-L identity remains unproven.
footprintProblem: merged
Candidate verified identical to rounds/stage-6.gltf; gambrel rear addition and added long-side shutters are retained/improved, window regularity kept.
Regression check vs stage 3: massing/shutters improve on stage 3, but dormer removal contradicts the nomination text (4 south + 1 north) and offsets the shutter gain.
No net change from stage-5 mean 3.40, still HELD below pass bar.
