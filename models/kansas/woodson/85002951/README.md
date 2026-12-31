---
nrhp_ref: '85002951'
name: Woodson County Courthouse
state: kansas
county: woodson
city: Yates Center
address: Courthouse Sq. between Main, Rutledge, State, and Butler Sts.
gers_id: 956496eb-2cfc-40c7-8f95-ecc7e949d5b1
overture_version: 1
status: finished
held_reason: null
lon: -95.73311615
lat: 37.881900925
eave_height_m: 11.2
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002951.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002951.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002951
sculpt: sculpt.py
anchor:
  lon: -95.73311615
  lat: 37.881900925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004d8ef117e9ee57c06df82702e6f04240392861a6edee57c02b37ac04e6f0424063a70ea8edee57c0b2d7bb3fdef04240770d9f19e9ee57c088580e3edef042404d8ef117e9ee57c06df82702e6f04240
  bbox:
  - -95.7332554
  - 37.8817823
  - -95.7329769
  - 37.8820196
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002951 — Woodson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge scores 3.5/3/3.5/4/3 = 3.4 HELD, footprintProblem: too-big (see JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

1899 two-story red-brick courthouse, partly-raised limestone basement, unfinished attic, 74ft EW x84ft NS, hipped principal roof, square cupola at peak, slightly-projecting square corner blocks with pyramidal roofs, gable centre pavilion/pediment each wall with narrow vertical window, four entrances (E/S/W round-arched with flat porch brick piers; N rusticated limestone arch no porch), tall slender flat-top windows stone lintels/stringcourses, stone-framed round-arched attic windows low over 2nd windows, modillion cornice. Photo south facade viewed.

## Match decision

Chosen named GERS score 130.0 point-in-footprint dist 0 area 644.5m2, margin 116.7; footprint 24.5EWx26.2NS vs stated 74x84ft (22.6x25.6m) plus projections. Identity confident.
Anchor = footprint ring vertex-mean (-95.73311615, 37.881900925), never the NRHP point
(-95.73316823399995, 37.881867259000046). Candidate score 130.0, dist 0.0 m,
area 644.5 m², sources OpenStreetMap.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×26.2 m block on footprint axes
   (u=EW, v=NS, angle 0°), roof/tower/pavilion massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign/tablet bands
   as documented; lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): denser rhythm: paired corner-block windows + intermediate bays + triple centre group (~9 tall windows/face with round-arched attic lights), slimmed corner blocks/cupola (taller), pavilions inside footprint, shallower porches with stout brick piers, modillion brackets. Regression check vs stage 3: window regularity/bay rhythm preserved, no complexity added without evidence; verified no-arg run writes candidate.gltf and render checked.

Heights eave 11.2 m / total 18.6 m from nomination form and
photo proportion (see sculpt.py docstring). Wall [0.55, 0.27, 0.2, 1], roof [0.3, 0.28, 0.28, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Independent judge — 85002951 Woodson County Courthouse

Scores: 3.5/3/3.5/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Window count/rhythm is too sparse — four bays plus centre per face where the south photo shows paired windows in the corner blocks and a triple centre group (about nine tall windows with round-arched attic lights above), and corner-block windows are obscured by the oversized corner masses.
footprintProblem: too-big

Evidence: Section 7 (1899, two-story red brick, partly-raised limestone basement, 74x84 ft, hipped roof, square cupola, slightly-projecting square corner blocks with pyramidal roofs, gable centre pavilion each wall with narrow vertical window, E/S/W round-arched entrances with flat porch on brick piers, N rusticated limestone arch without porch, tall slender flat-top windows with stone lintels/stringcourses, round-arched attic windows, modillion cornice) and south-facade photo, compared with candidate render and sculpt.py.
Critique: Massing/roof 3.5 — hip, corner pyramids, centre gables and cupola all present, but cupola is squat/wide, corner blocks are heavy, and pavilions/porches project beyond the footprint. Openings/bays 3 — tall windows with attic arches and stringcourses are the right type and regular, but undercounted as above. Features 3.5 — porches on E/S/W only, north arch without porch, pediment slit windows and bands present; porch piers are thin/table-like and modillions are only a plain band. Materials/color 4 — red brick, limestone basement/trim, dark roof per spec. Footprint fit 3 — named, point-in, dimensions close, identity confident; modelled projections overshoot the footprint.
Regression/detail check: Window regularity good with no irregular overlaps; silhouette checked — cupola (not spire/statue) present but too squat, corner pyramidal roofs correct, no dormers or chimneys documented, signage not expected.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + south-facade photo (cache-ks2-4) vs stage-5 render, compared with stage-3.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: denser paired/triple window rhythm and taller cupola now read, but corner blocks remain heavy/blank, porch piers still table-like, and base slab protrudes beyond walls.
footprintProblem: none
Critique: massing/roof 3.5 (hip, corner pyramids, centre gables, cupola present and slimmed), openings/bays 3.5 (paired corner + intermediate + triple centre with round-arched attic lights, regular), features 3.5 (E/S/W porches, north arch without porch, modillion brackets, slit windows), materials/color 3.5 (red brick/limestone/dark roof coded, brick washes tan), footprint fit 3.5 (named point-in, dimensions close, pavilions inside; prior too-big overshoot resolved apart from base slab).
Regression/detail check: window regularity good, no irregular overlaps vs stage-3; cupola correctly not spire/statue, corner pyramids correct, no dormers/chimneys/signage expected.
