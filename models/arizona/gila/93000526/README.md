---
nrhp_ref: '93000526'
name: Pinal Ranger Station
state: arizona
county: gila
city: Globe
address: S of Globe, Tonto NF
gers_id: c97a8116-79f7-4a66-89aa-22fe87f4ab39
overture_version: 4
status: held
held_reason: identity assumptive nearest dwelling 10.9m
lon: -110.77083365
lat: 33.37769125
eave_height_m: 3.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000526
sculpt: sculpt.py
anchor:
  lon: -110.77083365
  lat: 33.37769125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e782442454b15bc0ea89f89859b0404063f7787c56b15bc0aefb7db559b040401b310e8956b15bc05732b6c656b040409fbcd93054b15bc092c030aa56b04040e782442454b15bc0ea89f89859b04040
  bbox:
  - -110.7709067
  - 33.3776448
  - -110.7707606
  - 33.3777377
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: identity assumptive nearest dwelling 10.9m
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000526 — Pinal Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Spanish-type Forest Service dwelling, hollow ceramic tile stucco walls, rectangular plan living room/front porch projecting left, flat parapeted main roof rolled asphalt, low-pitch Spanish-tile porch roof fully enclosed, center panel entry, recessed simulated-arched focal windows. Main dwelling only of 3 contributing. Photos viewed.

## Match decision

Chosen GERS `c97a8116-79f7-4a66-89aa-22fe87f4ab39` v4, score 29.1, dist 10.9 m,
area 131.7 m², name None, sources ['Microsoft ML Buildings'].
Nearest substantial candidate dist 10.9m area 131.7m2; assumptive, barn/garage is separate 210m2 candidate.
Anchor = footprint ring vertex-mean (-110.77083365, 33.37769125), never the NRHP point [-110.77092371699996, 33.37783516700006].
Identity flag: identity_held: assumptive nearest dwelling.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.3×9.9 m block on footprint axes (u at 178.4°, front at +v), flat roof.
2. Openings/features: 1 floor(s), 4 front bays, 3 side bays, arch openings per Section 7/photos.
3. Refinement: porch, stepped_parapet, steps, chimney as documented; lettering not modelled.

Heights eave 3.6 m / total 4.4 m from nomination form and photo proportion.
Palette wall [0.86, 0.8, 0.7, 1], roof [0.6, 0.4, 0.3, 1], texture stucco. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Enclosed Spanish-tile porch projecting left replaces full-width open columned porch; flat parapeted rolled-asphalt main roof (dark slab) with tile-coloured porch roof only; invented chimney and centred stepped parapet removed; single centre panel entry. Regression: arched focal windows retained, one door.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 93000526 Pinal Ranger Station

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Full-width open columned porch and tile-coloured flat slab contradict enclosed Spanish-tile porch projecting left and flat parapeted rolled-asphalt main roof; invented chimney and centred stepped parapet.
footprintProblem: none

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 3/5, footprint fit 4/5.
- Full-width open columned porch and tile-coloured flat slab contradict enclosed Spanish-tile porch projecting left and flat parapeted rolled-asphalt main roof; invented chimney and centred stepped parapet.

## Regression / detail check
Arched focal windows present and regular; two front doors overstate centre panel entry. Chimney/parapet are silhouette errors. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Enclosed Spanish-tile porch projecting left, flat parapeted dark main roof, single centre entry and arched focal windows now match, though porch-roof geometry is a little messy.
footprintProblem: none
Regression: full-width open porch, tile-coloured main slab, invented chimney and centred stepped parapet removed; one door retained.
