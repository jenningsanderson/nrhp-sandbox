---
nrhp_ref: '100010299'
name: Hotel Josephine
state: kansas
county: jackson
city: Holton
address: 501 Ohio Avenue
gers_id: f6cf7049-c215-48ff-84f6-c6b058309d3c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; score21.6 fragment rejected
lon: -95.7337862
lat: 39.4651261
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010299
  khri_nomination: https://khri.kansasgis.org/photos_docs/085-168_38.pdf
sculpt: sculpt.py
anchor:
  lon: -95.7337862
  lat: 39.4651261
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001cbfa6bdf7ee57c0820cd3ad8dbb4340ab798ec8f7ee57c069739cdb84bb4340ace122f7f4ee57c098f738d384bb43401d273becf4ee57c0b2906fa58dbb43401cbfa6bdf7ee57c0820cd3ad8dbb4340
  bbox:
  - -95.7338735
  - 39.464991
  - -95.7336989
  - 39.4652612
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; score21.6 fragment rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010299 — Hotel Josephine

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1889 two-story Commercial Italianate hotel, NW corner 5th/Ohio, bright red painted brick, white painted stone foundation/accents, flat roof with parapet and decorative cornice, tall 2nd-story windows with limestone accents, tall arched 1st-floor south windows, corner entry (SE, altered, dome removed), 1-story concrete south porch with wrought-iron railing and fabric awning/sign, east facade three sections with many windows and two 1st-floor bay windows, north rear 6 windows + garage door, west deck/arched basement doors. KHRI nomination Section 7 + historic figures viewed; no modern photo sheet in KHRI PDF.
KHRI nomination (085-168) Section 7 + Sanborn/historic figures viewed; NPS pdfhost placeholder (not digitized); no modern exterior photo sheet in KHRI PDF, bay counts from text. Mapillary not used.

## Match decision

Chosen GERS `f6cf7049-c215-48ff-84f6-c6b058309d3c` v1, score 21.6, dist 18.4 m,
area 442.9 m², sources ['OpenStreetMap']. REJECTED nearest 25ff45ed (score 34.1, 5.9m, 20.8m2 3.3x6.4m fragment, far too small for 2-story hotel). Chosen f6cf7049 OSM 442.9m2 14.8x29.8m, score 21.6, dist 18.4m (<=25m, Ohio Ave east side), size/orientation convergence with south front + long east facade. identity_held: assumptive match, NRHP point offset east into Ohio Ave.
Anchor = footprint ring vertex-mean (-95.7337862, 39.4651261), never the NRHP point [-95.73348699999997, 39.46506300000004].

## Model / stages / palette / heights

1 massing 14.8x29.8m 2-story flat-roof parapet block; 2 south/east tall-window rhythm, corner entry, rear garage door; 3 cornice/stringcourse/foundation bands, south porch+rail+awning, east bays. Heights eave 7.6/total 8.2m from 2-story photo/text proportion (no Overture height). Dome NOT modelled (removed).
Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm.

5. Stage-5 fix (judge HELD 3/3/3/3/2=2.8): SE corner entry rebuilt as diagonal corner door with awning (separate south/east doors removed); east facade articulated into three sections with piers and glazed (accent) bay windows with trim base/cap; north six windows + garage distinct; west rhythm reduced to upper windows + arched basement doors. Identity/footprint still assumptive identity_held (wrong-building flag unchanged, geometry fix only). Regression check vs stage-3: no complexity added without evidence; window regularity preserved. Verified no-arg run writes candidate.gltf = rounds/stage-5.gltf; render viewed.

## Judge reviews

# Independent judge — 100010299

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity/footprint remain assumptive (score 21.6, 18.4m, nearest fragment rejected) and the altered SE corner entry is modelled as separate south/east doors, not a corner entry
footprintProblem: wrong-building

Evidence: KHRI Section 7 + historic figures (cache-ks2-7; no modern photo sheet) vs candidate render.
Massing/roof 3: two-story flat-roof parapet block, long east facade, south porch; dome correctly omitted as removed. Block is a plain rectangle with no three-section east articulation.
Openings/bays 3: tall second-story and arched first-floor south windows and regular east rhythm present; south counts (6/5) do not match text sections (3 + 7 windows/doors), east ten uniform bays simplify three sections, north three pairs + garage vs documented six windows + garage, west rhythm invented. Windows regular, no overlap regression.
Features 3: cornice/stringcourse/foundation bands, concrete porch, railing, fabric awning/sign band (lettering not modelled) and east bays present; bay windows are solid wall boxes rather than glazed bays, corner-entry awning does not make a corner entry.
Materials/color 3: bright red painted brick + white stone accents in palette, flat dark roof plausible.
Footprint fit 2: chosen 442.9m2 14.8x29.8m converges in size/orientation, but match is identity_held assumptive and NRHP point is offset into Ohio Ave; identity not verified.
Regression/detail: no dome/spire invented, correct; signage band without lettering acceptable, glazed-bay detail missing.

## Independent re-judge (stage-5)
Final scores: 3.5/3.5/3.5/3/2 = 3.1
Verdict: HELD
Largest discrepancy: Identity/footprint remain assumptive (score 21.6, 18.4 m, identity-held); stage-5 geometry fixes do not verify that this footprint is the hotel.
footprintProblem: wrong-building
Critique: SE corner entry rebuilt as diagonal corner door with awning, east facade articulated into three piered sections with glazed bay windows, north six windows + garage distinct, west rhythm reduced to evidence. Two-story flat-roof parapet block, south porch/awning, cornice/stringcourse and regular tall/arched rhythm read well; red painted brick/white stone palette plausible, sign lettering unmodelled. Regression/detail: dome correctly omitted (removed), no spire invented, window regularity preserved. Candidate == rounds/stage-5.gltf verified.
