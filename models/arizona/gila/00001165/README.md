---
nrhp_ref: '00001165'
name: Randall, Alfred Jason, House
state: arizona
county: gila
city: Pine
address: AZ 87
gers_id: 9e8a21bf-17f5-430c-9a3f-0671e553a00a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4546065
lat: 34.386442
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001165
sculpt: sculpt.py
anchor:
  lon: -111.4546065
  lat: 34.386442
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006519e25817dd5bc06bf294d5743141406519e25817dd5bc098da520779314140e1ecd63219dd5bc098da520779314140e1ecd63219dd5bc06bf294d5743141406519e25817dd5bc06bf294d574314140
  bbox:
  - -111.454663
  - 34.386378
  - -111.45455
  - 34.386506
publishable: false
footprint_problem: none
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
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001165 — Randall, Alfred Jason, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

One-story with full attic, log-cabin core enveloped NE/N, balloon-frame bevel wood siding elsewhere, asphalt-shingle gable roof slight eaves, west front porch 22.5x6 ft with gabled roof, diamond-cut board shutters, brick kitchen chimney. Main house only of 4 contributing. Photos viewed.

## Match decision

Chosen GERS `9e8a21bf-17f5-430c-9a3f-0671e553a00a` v1, score 49.8, dist 6.8 m,
area 146.9 m², name Randall House, sources ['OpenStreetMap'].
Named 'Randall House', score 49.8, dist 6.8m, area 146.9m2, margin 30.0.
Anchor = footprint ring vertex-mean (-111.4546065, 34.386442), never the NRHP point [-111.45473735799999, 34.386444537000045].
Identity flag: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.1×10.4 m block on footprint axes (u at 90.0°, front at +v), gable_u roof.
2. Openings/features: 1 floor(s), 4 front bays, 4 side bays, rect openings per Section 7/photos.
3. Refinement: porch, chimney, sign as documented; lettering not modelled.

Heights eave 3.4 m / total 6.2 m from nomination form and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.42, 0.4, 0.38, 1], texture wood. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Front cross-gable wing and gabled west porch (22.5x6 ft, within footprint depth) replace flat slab; wide sign band removed for small cross-gable sign; diamond-cut shutters added beside front windows; single front door (second invented door removed). Regression: side windows reduced, chimney retained, no dormers.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 00001165 Randall, Alfred Jason, House

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Single side-gable block with flat porch slab loses the front cross-gable/gabled west porch composition; an invented wide sign band sits under the eave instead of the small gable sign, and diamond-cut shutters are absent.
footprintProblem: none

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 4/5, footprint fit 4/5.
- Single side-gable block with flat porch slab loses the front cross-gable/gabled west porch composition; an invented wide sign band sits under the eave instead of the small gable sign, and diamond-cut shutters are absent.

## Regression / detail check
Windows are regular but two front doors are invented; chimney present. No dormer/statue; sign detail is wrong in scale/placement. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Cross-gable/gabled porch are present but read small and rear-offset in the render, while tan walls understate the white bevel siding and diamond shutters/small gable sign are illegible.
footprintProblem: none
Regression: flat slab and wide sign band removed, single door, no dormers; side windows sparse but regular, chimney retained.
