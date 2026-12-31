---
nrhp_ref: '85000334'
name: McCoy-Maddox House
state: new-mexico
county: san_juan
city: Aztec
address: NW corner of Maddox and NE Aztec Blvd.
gers_id: 677aef89-69b3-4fac-ae99-64b499cfc057
overture_version: 3
status: finished
held_reason: null
lon: -107.98969985
lat: 36.829377425
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000334
sculpt: sculpt.py
anchor:
  lon: -107.98969985
  lat: 36.829377425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000443756bd57ff5ac0d25dc8d92a6a424062da37f757ff5ac02648b6042a6a42408be31b6558ff5ac0a321e3512a6a4240fc0e8f0e59ff5ac092d6cee6276a42405d96653e56ff5ac09352d0ed256a4240ec6af29455ff5ac0395dbb59286a4240fde9509756ff5ac0cd02ed0e296a4240e0466f5d56ff5ac0e55828e3296a4240443756bd57ff5ac0d25dc8d92a6a4240
  bbox:
  - -107.9898106
  - 36.8292825
  - -107.9895985
  - 36.8294327
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000334 — McCoy-Maddox House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (NE street facade). McCoy-Maddox House c.1895 earliest Hipped Cottage, grey sandstone rubble foundation, Flemish/common bond brick, wood sills segmental splayed arches, chamfered porch posts cut-out brackets stick frieze, pointed shingles porch/dormer gables, small porch + two dormers added c.1900, 10ft-square hipped brick summer kitchen 30ft SW (not modelled). Photo: brick hip roof, central dormer, bay window, porch right.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `677aef89-69b3-4fac-ae99-64b499cfc057` v3, score 32.7, dist 7.3 m,
area 180.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Assumptive nearest <=25m: 180m2 residential/house footprint 7.3m NE of point at NW corner Maddox/NE Aztec Blvd, NE facade to street as documented; score 32.7, road evidence corner lot. Anchor unverified.
Anchor = footprint ring vertex-mean (-107.98969985, 36.829377425), never the NRHP point
(-107.98980571999999, 36.82926346100004).

## Model / stages / palette / heights

1. Massing: one-story brick hipped cottage, dormers front/rear.
2. Openings/features: segmental-arch windows, bay window, porch door.
3. Refinement: porch posts/brackets, dormer shingle gables, sandstone foundation band, chimney.

Heights eave 3.8 m / total 6.4 m: One story + hip/dormers from Section 7/photo.
Gaps/inference: Summer kitchen excluded (separate building); second dormer placement inferred.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Central gabled porch and large dormer of the photo are shrunk/misplaced; bay window absent

Stage-5 changes: central gabled porch at photo scale with chamfered posts, brackets/stick frieze and rail (was a side slab); large front dormer; grounded three-light bay window; dark sash instead of pale slabs; rubble foundation band. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85000334 McCoy-Maddox House (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85000334-render.png`, 4 azimuths; stage-2 render `85000334-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/2.5/4/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Central gabled porch and large dormer of the photo are shrunk/misplaced; bay window absent
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Brick hipped cottage with segmental-arch windows and dormer is recognisable, but windows render as pale slabs, the porch is a side slab with thin posts instead of the central chamfered-post porch with stick frieze, and dormer scale is far below photo.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: pointed shingles in porch/dormer gables, cut-out brackets, sandstone rubble foundation not readable; summer kitchen correctly excluded. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: central gabled porch at photo scale with posts/frieze, large front dormer, grounded three-light bay and dark sash now present. Long facade still differs from the photo's narrow steep-gabled front and foundation band is heavy.
Re-judge scores: 3/3.5/3.5/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Long facade vs photo's narrow steep-gabled front
footprintProblem: none
