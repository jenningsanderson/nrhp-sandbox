---
nrhp_ref: 83001134
name: Colony's Block
state: new-hampshire
county: cheshire
city: Keene
address: 4--7 Central Square
gers_id: e37679d9-af23-4f56-9bc2-a9c139b2f7d9
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-3): REJECTED top 5786c519 ''Central
  Square Terrace'' apartments 871.7m2 score115 point-in-footprint: 43.6m-deep east
  block behind Colony, wrong name/use/geometry. REJECTED 19188062 parking and a2dbcfff
  MoCo Arts by name/use. REASSIGNED e37679d9 v1 ''Colony Block''... footprint fit
  3 (JUDGE, mean 3.40 HELD)'
lon: -72.27778843333333
lat: 42.93401415
eave_height_m: 14.2
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001134
sculpt: sculpt.py
anchor:
  lon: -72.27778843333333
  lat: 42.93401415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001292bbbec51152c0297f52488d774540c53c2b69c51152c0f2310ee48f7745401c5f7b66c91152c0aa094735917745405d065218ca1152c012fb04508c774540239b502dc71152c024809bc58b77454012c0cde2c51152c0fa8a24308c7745401292bbbec51152c0297f52488d774540
  bbox:
  - -72.2779599
  - 42.933953
  - -72.277674
  - 42.9341189
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-3): REJECTED top 5786c519
    ''Central Square Terrace'' apartments 871.7m2 score115 point-in-footprint: 43.6m-deep
    east block behind Colony, wrong name/use/geometry. REJECTED 19188062 parking and
    a2dbcfff MoCo Arts by name/use. REASSIGNED e37679d9 v1 ''Colony Block''... footprint
    fit 3 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001134 — Colony's Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; assumptive reassigned, identity_held (exact name+floors, 46.6m from NRHP point). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7/inventory description read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1870 five-story French Second Empire block, brick facade in three divisions (north 3-bay, recessed center 4-bay, south 3-bay), three shopfronts + upper-floor entrance, arched/pointed/flat windows with sandstone bands/caps/keystones differing per floor/division, slate Mansard roofs differing per division (north straight diamond-pattern, center recessed near-vertical plain with 3-part dormer, south curved/projecting), flat shed roof to rear, narrower rear with evenly spaced sash, party side walls.

## Match decision

REJECTED top 5786c519 'Central Square Terrace' apartments 871.7m2 score115 point-in-footprint: 43.6m-deep east block behind Colony, wrong name/use/geometry. REJECTED 19188062 parking and a2dbcfff MoCo Arts by name/use. REASSIGNED e37679d9 v1 'Colony Block' floors=5 area314.9 dist46.6 name-sim0.92, facade ~16.5m on Central Square, depth ~20m - exact name/storeys/form convergence despite distance; identity_held assumptive.
Chosen GERS `e37679d9-af23-4f56-9bc2-a9c139b2f7d9` v1, score 23.1, dist 46.6 m,
area 314.9 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.27778843333333, 42.93401415), never the NRHP point
(-72.27710348099998, 42.93415158700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 88.0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, chimneys, porch/steps/rails as
   documented; lettering not modelled.
5. Stage-5 fix (judge 3/4/3/3/3, HELD): three Mansards differentiated — south curved via three stepped slopes, centre recessed near-vertical and lower, north one straight steep slope + shallow upper with diamond-pattern slate hint; fin-like dormers replaced by explicit wider/shorter cheeked dormers with caps, centre dormer truly 3-light. Bay/window regularity retained.

Heights eave 14.2 m / total 18.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83001134 Colony's Block
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 3/4/3/3/3 = 3.20
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Three Mansards collapse to similar shed slopes with fin-like dormers; differentiate north straight/diamond, recessed center, and curved south Mansards and fix dormer geometry.
footprintProblem: unsure-match
Section 7/photo: five-storey brick Second Empire, 3-4-3 divisions, three shopfronts, varied arched/pointed/flat fenestration, three distinct slate Mansards. Model gets division/bay counts, shopfronts, bands/brackets and rear sash rhythm broadly right. Render shows flat rear slab and dormers reading as spikes, losing the defining Mansard silhouette and patterned/curved slate. Brick/slate palette is plausible but sandstone detail is generic. Identity is assumptive-reassigned at 46.6m, though exact 'Colony Block' name, five floors and facade scale converge; footprint fit only 3.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Lower/recess the centre Mansard more (modelled top 18.1 m vs pavilions 18.2/18.6 m) and soften the crude diamond-slate hint tabs.
footprintProblem: unsure-match
Three Mansards are now differentiated (stepped-curved south, near-vertical recessed centre, straight north) and fin dormers replaced by wider cheeked dormers with a true 3-light centre dormer; bay regularity retained, no window regression.
Improvement from prior 3.20, but centre-Mansard height, generic sandstone and assumptive identity keep it HELD.
