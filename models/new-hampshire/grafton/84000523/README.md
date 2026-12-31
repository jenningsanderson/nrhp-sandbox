---
nrhp_ref: 84000523
name: Holderness Inn
state: new-hampshire
county: grafton
city: Holderness
address: Rt. 3
gers_id: a21265df-ec9b-48af-9067-7fc31a122a1e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-2): two adjacent footprints form main+wing
  L, wing identity/compass held (text NE, footprint west-north); shingle courses float
  proud of mansard slopes, footprint fit 2 (JUDGE stage-6 re-judge)'
lon: -71.589392125
lat: 43.731715
eave_height_m: 7.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000523
sculpt: sculpt.py
anchor:
  lon: -71.589392125
  lat: 43.731715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004966f50eb7e551c03aae4676a5dd4540c0b0fcf9b6e551c0d34cf73aa9dd454037e15e99b7e551c0a3c85a43a9dd45406765fb90b7e551c097e65608abdd45400ce6af90b9e551c0085a8121abdd4540dd611399b9e551c086afaf75a9dd45409b58e02bbae551c0562b137ea9dd45400ccc0a45bae551c04c1938a0a5dd45404966f50eb7e551c03aae4676a5dd4540
  bbox:
  - -71.589494
  - 43.731612
  - -71.589293
  - 43.731785
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-2): two adjacent footprints
    form main+wing L, wing identity/compass held (text NE, footprint west-north);
    shingle courses float proud of mansard slopes, footprint fit 2 (JUDGE stage-6
    re-judge)'
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000523 — Holderness Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Late-19th-c. 3.5-story main block gabled mansard, narrow south gable to Route 3, three-story perpendicular wing, one-story veranda around main (except rear) and wing south/east, clapboard lower stories, decorative shingle mansard slopes/gables, dormers, tall brick chimney west slope, triple windows flanking south entry, four second-story/three third/one gable south windows. Photo 1 viewed.

## Match decision

Chosen a21265df v4 (main, 259.9m2, dist8.0m) + 7ec7e1db v4 (wing, 354.9m2, dist5.7m, score34.3) adjacent L forming inn; identity_held on wing compass (text NE, footprint west-north). Rejected 71d2d584 similar rect 24.7m south across road and library/church name-similar.
Identity: assumptive identity_held: two adjacent footprints form main+wing L; nearest rect south rejected.
Anchor = footprint ring vertex-mean (-71.589392125, 43.731715), never the NRHP point [-71.58959243499999, 43.731605384000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 0.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): plain gable replaced by two-tier gabled mansard (steep shingle tier + inset shallow upper tier, broken south profile); veranda solid walls removed -- now open deck/columns/rails/roof slab on south, west and east; dormers moved off the south gable face into the east/west mansard slopes at regular rhythm. Two-footprint wing identity/compass remains held as recorded. South window counts (triple entry, 4/3/1) unchanged.

6. Stage-6 fix (re-judge after stage 5): decorative shingle now materially distinguished from clapboard -- proud dark shingle courses stepping up both mansard slopes (segmented clear of dormers), flared shingle eave band, and shingle courses across the south gable; lower clapboard stories stay plain. Two-footprint wing identity/compass remains held as recorded. South window counts and dormer rhythm unchanged.

Heights eave 7.2 m / total 11.8 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 84000523 Holderness Inn
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Gabled mansard is a plain gable, veranda is solid-walled, and two-footprint wing identity/compass is held.
footprintProblem: unsure-match
3.5-story main block plus perpendicular wing and wraparound veranda give broad inn massing.
South triple/entry and upper window counts are attempted; dormers are present.
Decorative shingle mansard/gables are not distinguished; veranda columns sit in solid trim walls.
Main+wing are two adjacent footprints with compass disagreement; identity held.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: Two-footprint wing identity/compass remains held and decorative shingle is not materially distinguished from clapboard.
footprintProblem: unsure-match
Stage-5 two-tier gabled mansard, open veranda (deck/columns/rails, no solid walls), and dormers moved into mansard slopes fix the named defects; south 4/3/1 counts unchanged.
No regression vs stage 3. Improvement over prior 3.0, but assumptive wing identity keeps footprint fit below the bar.

## Re-judge after stage 6
Re-judge scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Shingle courses float proud of the mansard slopes as segmented slats; seat them on the slope surface. Wing identity/compass also held.
footprintProblem: unsure-match
Stage-6 dark courses do distinguish shingle from clapboard and south counts/dormer rhythm are unchanged, but in render the segmented course boxes hover off both slopes, reading as broken slats rather than shingle texture — a regression vs stage 5.
Mean falls from prior 3.2; two-footprint wing identity keeps footprint fit below the bar regardless.
