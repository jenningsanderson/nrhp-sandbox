---
nrhp_ref: '99000108'
name: Perkins Store
state: arizona
county: gila
city: Young
address: AZ 288, 1.5 mi. SW of Young
gers_id: b6e5d932-ac06-430c-92a4-6839daae0b7f
overture_version: 1
status: held
held_reason: identity assumptive nearest 10.8m
lon: -110.961264
lat: 34.09596894
eave_height_m: 3.2
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000108
sculpt: sculpt.py
anchor:
  lon: -110.961264
  lat: 34.09596894
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001b1b704c85bd5bc0f77c282c4c0c4140c1429c3d86bd5bc0aa2798d64b0c4140980ba6ab85bd5bc0b29a536e470c41406ee81cf285bd5bc041272955470c41408ceabead85bd5bc0faaead44450c41404b46843584bd5bc0006ce5ca450c414039c1edbf84bd5bc0b0d69af7490c4140fd60850085bd5bc0fea1f4e0490c41401b1b704c85bd5bc0f77c282c4c0c4140
  bbox:
  - -110.9613184
  - 34.0958639
  - -110.9611944
  - 34.0960746
publishable: false
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity assumptive nearest 10.8m
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000108 — Perkins Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Long low one-story tabular sandstone store 72x15 ft, two-foot walls, side-gabled corrugated/tin roof, few double-hung windows east/west (defensive rifle ports), door near NW corner (original NE), sandstone fireplace/chimney north end flanked by rifle ports, later screened woodframe porch. Photos viewed.

## Match decision

Chosen GERS `b6e5d932-ac06-430c-92a4-6839daae0b7f` v1, score 29.2, dist 10.8 m,
area 153.2 m², name None, sources ['OpenStreetMap'].
Nearest candidate dist 10.8m area 153.2m2 vs documented 100m2 + porch/additions; assumptive.
Anchor = footprint ring vertex-mean (-110.961264, 34.09596894), never the NRHP point [-110.96122024999994, 34.09616663400004].
Identity flag: identity_held: assumptive nearest.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.3×8.5 m block on footprint axes (u at 102.2°, front at +v), gable_u roof.
2. Openings/features: 1 floor(s), 4 front bays, 2 side bays, rect openings per Section 7/photos.
3. Refinement: porch, chimney, steps as documented; lettering not modelled.

Heights eave 3.2 m / total 4.8 m from nomination form and photo proportion.
Palette wall [0.62, 0.55, 0.45, 1], roof [0.55, 0.5, 0.46, 1], texture stone. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Store modelled at documented 72x15 ft depth inside too-big footprint (long low block, not 8.5 m deep); few defensive openings/rifle ports, single door near corner, north-end sandstone chimney flanked by rifle ports, partial screened porch only. Regression: side gable/stone retained, full-width porch and extra doors/windows removed.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 99000108 Perkins Store

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Depth 8.5 m vs documented 15 ft (4.6 m) store plus porch, with two doors/four front windows and full-width porch contradicting few defensive openings/rifle ports and door near corner.
footprintProblem: too-big

## Critique
- Massing/roof 3/5, openings/bays 2/5, features 3/5, materials/color 4/5, footprint fit 3/5.
- Depth 8.5 m vs documented 15 ft (4.6 m) store plus porch, with two doors/four front windows and full-width porch contradicting few defensive openings/rifle ports and door near corner.

## Regression / detail check
Long low stone massing, side gable and north chimney present; windows regular but too numerous. No invented dormer/signage. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Long low store is now modelled at documented 72x15 ft depth inside the too-big footprint with few defensive openings/rifle ports, corner door, north sandstone chimney and partial screened porch; stone coursing remains generic.
footprintProblem: too-big
Regression: full-width porch and extra doors/windows removed; side gable/stone retained, no signage invented.
