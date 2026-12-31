---
nrhp_ref: '82002334'
name: Aetna Hose, Hook and Ladder Company Fire Station No. 2
state: delaware
county: new_castle
city: Newark
address: 31 Academy St.
gers_id: e6f34764-5f98-4441-8220-831e31c87ab4
overture_version: 2
status: held
lon: -75.74915864166667
lat: 39.68218868333333
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002334
anchor:
  lon: -75.74915864166667
  lat: 39.68218868333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000952c27a1f4ef52c0b93e62aa4fd74340fa6761aaf4ef52c04f3283424ed7434073a7cf69f1ef52c067fe87aa4ed74340ccc12275f1ef52c09696917a4fd74340039fd5b8edef52c06c45f69c4fd74340278f5d58edef52c0639ef06d55d743404a8a7e23f0ef52c0518f238c55d74340e4654d2cf0ef52c010ba3ab654d743403ccdb85ff4ef52c01c4e4f0e55d74340533d997ff4ef52c0cf5a1b7453d743408995760ff5ef52c08261af6653d74340e2afc91af5ef52c09077fd3850d74340952c27a1f4ef52c0b93e62aa4fd74340
  bbox:
  - -75.749335
  - 39.6820758
  - -75.7488614
  - 39.6822982
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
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
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002334 — Aetna Hose, Hook and Ladder Company Fire Station No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

two story, rectangular building with secondary wings added to the north, south and east rear... random coursed ashlar... stone water table... white wood trim... gable roof... pedimented cross gable and frame cupola at rear... shed dormers... wide eaves, boxed cornice, semi-circular fanlight at each gable end... side wings flat roof with full entablature... central pedimented pavillion with palladian window at second story of main west facade... single story stone porch with stone pillars, entablature, balustrade. 1941 side additions, 1956 rear engine bays. Photos 70-71.

## Match decision

Top candidate point-in-footprint; Overture name says 'Station No. 9' (renumbered) but 31 Academy St. address/point/name stem converge on historic No. 2. Candidate 639a1989 'Station No. 1' 34.7 m north rejected. 789 m2 footprint includes 1941 wings + 1956 rear bays, subdivided. Chosen GERS e6f34764-5f98-4441-8220-831e31c87ab4 v2, score 114.5,
dist 0.0 m, area 789.1 m2, Overture height 5.07558536529541,
name 'Aetna Hose, Hook and Ladder Company Fire Station No. 9', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.98 'Aetna Hose, Hook and Ladder Company Fire Station No. 9'"]. NRHP point [-75.74925227599994, 39.68217086000004]
(never the anchor). Anchor = footprint ring vertex-mean
(-75.74915864166667, 39.68218868333333), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   chimneys/dormers/porches as documented.

Heights: eave 7.2 m, total 11.4 m. Central eave 7.2/ridge 10.8 m, cupola 11.4 m, side wings 6.4 m flat, rear addition 5.8 m from Photos 70-71; Overture height 5.08 m not total.

## Uncertainties

Central/wing/rear splits inferred from footprint steps + text; cupola/dormer exact positions approximate; anchor unverified. Unseen elevations follow the documented bay rhythm.

## Stage-5 fix (NF13)

Central block reoriented to photographed west facade: 17 m long west facade
(x=-14.5, y -8.5..8.5), 12 m deep, ridge north-south with fanlights in the
north and south gable ends above the set-back flat-roof 1941 wings.
Central pedimented pavilion (Palladian window, pediment fanlight) over the
stone-pillared porch/balustrade; four engine doors spaced along the west
facade plus wing west doors. 1956 rear addition shrunk/lowered to
17.5x13 m at 5.0 m (subordinate, low rear connector inferred), three east
engine bays; cupola on ridge, shed dormers on rear east slope.
Render-checked front and rear; candidate copied to `rounds/stage-5.gltf`
(cmp identical).

## Judge reviews

# Judge — 82002334 Aetna Hose Fire Station No. 2 (separate critical judge, NJ13)

Final scores: 2.5/3.0/3.0/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Central block is modelled 25.2 m deep east-west with ridge east-west and cross-gable at the west end, whereas the photos/text show a long west facade with central pedimented pavilion and fanlights in the north/south gable ends (ridge north-south).
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — point-in-footprint at 31 Academy St., 'Station No. 9' name is the renumbered No. 2, Station No. 1 candidate 34.7 m north correctly rejected; but the 789 m2 footprint merges central block, 1941 side wings and 1956 rear engine bays and the subdivision proportions are unconvincing.
Justification: Stone palette with white trim, water table, entablature bands, flat-roof side wings, rear engine-bay addition, cupola, shed dormers, fanlights, Palladian window and stone porch/balustrade are all attempted. However west-facade engine doors plus centre door are crowded into a 12.9 m facade, fanlights sit on the cross-gable slice ends rather than the main gable ends, cupola/dormers are undersized in the render, and the rear addition dominates. Re-orient central massing to the photographed west facade before pass.

## Re-judge — stage 5 (separate judge, NR11)

Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: The 1956 rear engine-bay addition (17.5x13 m) still has a larger plan than the central block and dominates the rear, and the merged-footprint subdivision (wings/connector/rear splits) remains inferred rather than evidenced.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — point-in-footprint at 31 Academy St., 'Station No. 9' name is the renumbered No. 2, Station No. 1 candidate 34.7 m north correctly rejected; 789 m2 footprint merges central block, 1941 wings and 1956 rear bays.
Justification: Stage-5 fix verified in render (candidate = stage-5.gltf): central block reoriented to the photographed 17 m west facade with ridge north-south, fanlights now in the north/south gable ends above the set-back flat-roof wings, central pedimented pavilion with Palladian window over the stone-pillared porch/balustrade, four engine doors spaced along the west facade, cupola and shed dormers on the rear slope, rear addition lowered to 5.0 m. Stone palette [0.48,0.42,0.36] with white trim and dark roof matches the random-coursed ashlar/white-trim description; no regression in opening regularity. Held just below pass on footprint fit and the still-dominant rear addition within the merged polygon.
