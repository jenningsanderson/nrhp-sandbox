---
nrhp_ref: 83004015
name: Cabot, Louis, House
state: new-hampshire
county: cheshire
city: Dublin
address: Windmill Hill Rd.
gers_id: 157ae96e-39ce-49e4-b9d0-e1fb413982b4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-4): Chosen GERS `157ae96e-39ce-49e4-b9d0-e1fb413982b4`
  v4, score 13.8, dist 26.2 m, area 385.8 m². assumptive identity_held: 26.2m (just
  over 25m) but massive 385.8m2 complex outline converges with massive square 3.5-story
  house + angled rear wing; next candidate... footprint fit 2 (JUDGE, mean 3.20 HELD)'
lon: -72.0364388125
lat: 42.89068574375
eave_height_m: 9.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004015
sculpt: sculpt.py
anchor:
  lon: -72.0364388125
  lat: 42.89068574375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000070213427540252c0377b5688fd714540821c9430530252c0bfe8972dfe7145408e120544520252c02b29c12cfe7145408e120544520252c0dbc1887d02724540ac25789e530252c0dbc1887d027245408d093197540252c0ebf2f79c057245403f694d98550252c0bc8800f104724540ecdd1fef550252c0eb7c2e0906724540034b64d5560252c0eb7c2e0906724540ceaacfd5560252c0aa5f8ec305724540dafc6431560252c0f8a6e9b303724540a45cd031560252c0db79d10d037245404be658de550252c064bf3802027245404be658de550252c0d04d51e4ff7145408701a667550252c0b30ccc65fe7145408701a667550252c0cc3a2d89fd71454070213427540252c0377b5688fd714540
  bbox:
  - -72.03655
  - 42.8905497
  - -72.0362711
  - 42.8908092
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-4): Chosen GERS `157ae96e-39ce-49e4-b9d0-e1fb413982b4`
    v4, score 13.8, dist 26.2 m, area 385.8 m². assumptive identity_held: 26.2m (just
    over 25m) but massive 385.8m2 complex outline converges with massive square 3.5-story
    house + angled rear wing; next candidate... footprint fit 2 (JUDGE, mean 3.20
    HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004015 — Cabot, Louis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1887-88 massive square Shingle Style house, 3.5 stories, 2.5-story gabled wing at angle to rear, verandahs and bay windows, large projecting gabled double dormer on front, bordered 2/2 sash, white painted surfaces (orig dark), dark shutters in photo, two tall brick chimneys, clipped/steep gables. Massive 4-story barn in complex is a separate footprint, not modelled. Photo viewed facing NE: front gable left, verandah wrapping front+side.

## Match decision

Chosen GERS `157ae96e-39ce-49e4-b9d0-e1fb413982b4` v4, score 13.8, dist 26.2 m,
area 385.8 m². assumptive identity_held: 26.2m (just over 25m) but massive 385.8m2 complex outline converges with massive square 3.5-story house + angled rear wing; next candidate 168m rejected by distance/size.
Anchor = footprint ring vertex-mean (-72.0364388125, 42.89068574375), never the NRHP point
(-72.03594566499999, 42.89056565300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°),
   roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: chimneys, porch/pergola/verandah, bands, steps as documented.

Eave 9.0m/total 13.0m from 3.5-story form + photo; Overture height 5.2m rejected as ML underestimate for 3.5 stories. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.80, FP2 too-big): main reduced 18x16.7m to square 13x13m 3.5-storey mass inside footprint, narrower 2.5-storey rear wing, wrapping verandah with deck/columns/rail front+east, projecting 2-storey bay windows front+east, shutters, brick chimneys. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004015 Cabot, Louis, House
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 3/3/3/3/2 = 2.80
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Reduce the 18x16.7m main block/wing to the photo's square 3.5-storey mass and build real wrapping verandahs/bay windows.
footprintProblem: too-big
Inventory/photo: massive square 3.5-storey Shingle Style house, angled 2.5-storey rear wing, verandahs, bay windows, large projecting gabled double dormer, bordered 2/2 sash, white surfaces, two tall chimneys. Model has wing, dormers, verandah roof strips/columns and chimneys, but main block is oversize rectangular, verandahs lack deck/depth, bay/curved-eyebrow detail is absent and windows are a regular grid. White shingle palette is plausible. Assumptive 26.2m, 385.8m2 complex footprint is too big/uncertain.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Oversize assumptive complex footprint still unverified; bay windows remain rectangular, not curved/eyebrow.
footprintProblem: too-big
Square 13x13m 3.5-storey mass replaces 18x16.7m block, with narrower rear wing, wrapping verandah deck/columns/rail, two-storey bays, double dormer and tall brick chimneys. Regular sash retained; shutters only on upper front is a minor gap, no complexity regression. Improvement from prior 2.80, held on footprint 2.
