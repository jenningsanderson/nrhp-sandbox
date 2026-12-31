---
nrhp_ref: '04000146'
name: Miller, Pryor, House
state: arizona
county: gila
city: Pine
address: 3800 AZ 87
gers_id: 64dcc067-2093-41e9-ae03-c69047380c7c
overture_version: 2
status: finished
held_reason: null
lon: -111.45507448
lat: 34.38551623
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000146
sculpt: sculpt.py
anchor:
  lon: -111.45507448
  lat: 34.38551623
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d7b2c6ea20dd5bc06df24a485a314140e9efa5f020dd5bc0921c55f2563141408b4c65f61edd5bc0982144e856314140446ff1f01edd5bc007b7103f5a314140d7b2c6ea20dd5bc06df24a485a314140
  bbox:
  - -111.4551355
  - 34.3854647
  - -111.4550135
  - 34.3855677
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000146 — Miller, Pryor, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1898 sandstone house approx 36x34 ft, T/cross-wing double-gable facade giving dormer impression, composition shingles, full-width post-and-beam front porch (replacement), bay window south side, fixed glass windows replacing dual sets. Photos viewed (looking west).

## Match decision

Chosen GERS `64dcc067-2093-41e9-ae03-c69047380c7c` v2, score 39.0, dist 1.0 m,
area 124.8 m², name Farmers Market, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 39.0, dist 1.0m, area 124.8m2 vs documented ~114m2; margin 7.8 over 6.9m2 shed.
Anchor = footprint ring vertex-mean (-111.45507448, 34.38551623), never the NRHP point [-111.45514583499994, 34.38554119400004].
Identity flag: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.3×11.1 m block on footprint axes (u at 89.4°, front at +v), gable_u roof.
2. Openings/features: 1 floor(s), 4 front bays, 3 side bays, rect openings per Section 7/photos.
3. Refinement: porch, dormers2, steps as documented; lettering not modelled.

Heights eave 3.6 m / total 6.4 m from nomination form and photo proportion.
Palette wall [0.72, 0.6, 0.45, 1], roof [0.45, 0.42, 0.4, 1], texture stone. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

T/cross-wing double-gable facade built as two projecting front wings with gable ends (dormers removed); south/east bay window added within footprint width; single centre door behind full-width porch (second door removed). Regression: porch/openings retained, no chimney/signage invented.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 04000146 Miller, Pryor, House

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Documented T/cross-wing double-gable facade is reduced to two small dormers on a plain side-gable roof; south bay window is absent.
footprintProblem: none

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 3/5, materials/color 4/5, footprint fit 4/5.
- Documented T/cross-wing double-gable facade is reduced to two small dormers on a plain side-gable roof; south bay window is absent.

## Regression / detail check
Full-width porch and regular openings read well; two front doors overstate entries. No invented chimney/signage; dormers are the silhouette error. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Projecting double-gable wings are somewhat exaggerated and front openings are sparse, though the T/cross-wing composition, south bay and full-width porch now read.
footprintProblem: none
Regression: dormers and second door removed; porch and stone palette retained, no invented chimney/signage.
