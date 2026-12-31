---
nrhp_ref: '100005948'
name: Howard National Bank
state: kansas
county: elk
city: Howard
address: 147-149 North Wabash St.
gers_id: 75e4a0d7-cc20-481d-947d-a90bee35cb93
overture_version: 4
status: finished
held_reason: null
lon: -96.26314419
lat: 37.46986243
eave_height_m: 9.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005948.pdf
  kshs_nomination: https://www.kansashistory.gov/resource/national_register/nominationsNRDB/KS_ElkCounty_HowardNationalBank_Listed12222020_reduced.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005948
sculpt: sculpt.py
anchor:
  lon: -96.26314419
  lat: 37.46986243
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008a7b8736db1058c0463fbf9426bc4240aef54542db1058c0361488e821bc4240ffc7ae59d31058c0542d33b621bc4240b8ea3a54d31058c041d076f123bc424063cc0292d51058c02389b9ff23bc4240872fb88bd51058c04611ad7026bc42408a7b8736db1058c0463fbf9426bc4240
  bbox:
  - -96.2633825
  - 37.4697788
  - -96.2628985
  - 37.4699274
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005948 — Howard National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1888 two-part Richardsonian Romanesque rusticated stone block, SE corner Washington/Wabash, full 2 stories sloping/tapering parapet, bank basement, NW turret coned roof+spire 4 windows/level, W 3 bays pointed-arch recessed main entrance 6 steps marble columns tri-part tympanum, round-arch 2nd windows smooth hoods, pressed-metal emblem/cornice, N 8 upper round-arch (4E+1+3W) D/W/D/W+door+3 lower, pointed-arch N entrance; 149 S storefront cast-iron/wood central inset door+transom 4 display windows bulkhead, 2 round-arch upper, brick replacement parapet, quoining. KSHS nomination+Photos1-2 viewed (NPS pdf not digitized).

## Match decision

Chosen GERS `75e4a0d7-cc20-481d-947d-a90bee35cb93` v4, score 90.0, dist 0.0 m,
area 576.2 m², sources Microsoft ML Buildings. score90 point-in-footprint margin65.7 area576.2m2 L-outline = north bank full-depth + south 149 shallower, matches two-building plan; vault in L not separately footprinted, flagged.
Anchor = footprint ring vertex-mean (-96.26314419, 37.46986243), never the NRHP point [-96.26318399999997, 37.46982500000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.8×16.4 m bbox on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/turret/steps/sign bands as documented;
   lettering not modelled.

Heights eave 9.5 m / total 14.5 m from nomination form and
photo proportion (see sculpt.py). Gaps/inference flagged in match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (KSHS where NPS not digitized) were sufficient.

5. Stage-5 fix (judge HELD 3/4/3/3/4=3.4): stepped sloping/tapering parapets on west+north bank frontages and brick (roof-mat) stepped parapet at 149; vault in L rebuilt with segmented arched/barrel roof and fan end walls; arched windows added to court-facing south wall of north bank. Regression check vs stage-3: no complexity added without evidence; window regularity preserved. Verified no-arg run writes candidate.gltf = rounds/stage-5.gltf; render viewed.

## Judge reviews

# Independent judge — 100005948

Scores: 3/4/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: flat uniform roof/parapet slabs replace the documented sloping/tapering parapets, and the vault in the L reads as a detached shed rather than an arched-roof office in the court
footprintProblem: none

Evidence: KSHS Section 7 + Photos 1-4 exterior (cache-ks2-6 bank2-24..26) vs candidate render.
Massing/roof 3: two-part L plan (north bank full-depth, south 149 shallower), NW turret with coned roof/spire and two-story stone massing correct; parapet taper/slope and roof articulation missing, long south wall of north bank blank in render.
Openings/bays 4: W pointed-arch recessed entrance + round-arch upper windows, N eight upper round-arch with pointed-arch entrance, 149 storefront central door + four display windows + two arched upper; regular rhythm. East three windows are inference where text says obscured/door only.
Features 3: turret, emblem band (lettering not modelled), belt courses, quoins, steps present; marble columns/tri-part tympanum, pressed-metal cornice and smooth arch hoods only suggested.
Materials/color 3: rusticated stone palette plausible; brick replacement parapet at 149 reduced to a west accent strip, cast-iron/wood storefront not distinguished.
Footprint fit 4: score90 point-in-footprint, L outline matches two-building plan; vault not in footprint but documented in L.
Regression/detail: turret cone/spire silhouette correct; no invented dormers/chimneys.

## Independent re-judge (stage-5)
Final scores: 3.5/4/3.5/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Stepped sloping/tapering parapets are present but read as a thin toothed strip in render rather than bold tapering stone parapets; vault barrel roof in the L is segmented/messy and court-facing south wall remains largely blank.
footprintProblem: none
Critique: Two-part L massing, NW turret with coned roof/spire, pointed/round-arch openings, 149 storefront and score-90 point-in L footprint all hold; arched vault and added court windows address stage-3 faults. Materials weakest: rusticated stone plausible, brick replacement parapet at 149 and cast-iron/wood storefront barely distinguished, emblem lettering unmodelled. Regression/detail: turret silhouette correct, no invented dormers/chimneys, opening rhythm regular. Candidate == rounds/stage-5.gltf verified.
