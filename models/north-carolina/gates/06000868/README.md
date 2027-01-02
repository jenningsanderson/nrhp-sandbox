---
nrhp_ref: 06000868
name: Eure--Roberts House
state: north-carolina
county: gates
city: Gatesville
address: 212 W. Main St.
gers_id: 27287446-6941-43d7-8fd0-753ce99e6f2d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m on Main St; identity held pending
  judge
lon: -76.75254413
lat: 36.40663997
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000868
  substitute_evidence: https://en.wikipedia.org/wiki/Eure-Roberts_House
sculpt: sculpt.py
anchor:
  lon: -76.75254413
  lat: 36.40663997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000074a61a07283053c071be22090c3442402daf01b6283053c08708eef60f3442403ee94482293053c028767e9b0f3442405c19f961293053c0165344e10e3442401a0d2abb2a3053c088e013460e3442404375ceaa2a3053c0d54f49e70d344240913d8c5a2b3053c02ff76e980d3442406d0b85be2a3053c042b687180a3442403ecf9f362a3053c0b357c4550a3442403297af262a3053c054c554fa0934424051888043283053c0e99898d30a34424080513871283053c04d1652d90b34424074a61a07283053c071be22090c344240
  bbox:
  - -76.7526461
  - 36.4065545
  - -76.7524431
  - 36.4067372
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m on Main St; identity held pending
    judge
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: 2aa873d4-d181-4d50-8e59-d6653f62d4ce F3
  rejudge_agent: 952da55d-1dbf-4f6c-9efd-e81fda5cf3af RJ3 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000868 — Eure--Roberts House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: judge stage-4 scores 3/3/3.5/2.5/3 = 3.00, HELD (see JUDGE.md); stage-5 fix below, awaiting re-judge.

## Evidence

c.1850 large two-story side-gable frame dwelling, Queen Anne remodel c.1901: wraparound porch, bracketed cornice, shingled front gable; c.1850 smokehouse on property not modelled. NPS PDFs not digitized (placeholder); evidence from NC HPO-derived web text (Wikipedia/Gatesville history) cited in README. Colors inferred (white frame/grey roof), no photo viewed.
Substitute evidence cited: https://en.wikipedia.org/wiki/Eure-Roberts_House (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `27287446-6941-43d7-8fd0-753ce99e6f2d` v2, score 22.3, dist 17.7 m,
area 234.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate 17.7m, score 22.3, 234.2m2; article coordinates 36.40639,-76.75250 fall on this footprint centroid, converging with 212 W Main St. Second candidate 47m2 is smokehouse-scale, rejected as main house.
Anchor = footprint ring vertex-mean (-76.75254413, 36.40663997), never the NRHP point [-76.75226173499993, 36.40655573300006].
Identity: assumptive nearest <=25m on Main St; identity held pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-8, 8, -6, 6, 6.4, 'gable_u', 9.2)] on u-axis at 15°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.
5. Fix round (stage-5, addressing the judge's largest discrepancy): wraparound porch rebuilt: deck, sloped porch roofs front + east wrap, turned posts with capitals (centre post that blocked the door removed), and railing with an entrance gap on front, corner and east side; shingled front gable rebuilt as a true cross-gable from eave to ridge with an attic window; missing east-upper and west-ground side window rows added. Smokehouse still omitted (no verified location).

Palette wall [0.93, 0.9, 0.82, 1], roof [0.35, 0.36, 0.38, 1], accent [0.25, 0.3, 0.28, 1], texture wood.
Heights eave 6.4 m / total 9.2 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 06000868 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3/3/3.5/2.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Queen Anne wraparound porch wraps only front+east as flat slabs with no railing/turned posts, the shingled front gable is a dark-accent roof overlay intersecting the main roof, and the c.1850 smokehouse is omitted; colours, chimneys and bay count are inferred with no photo viewed (placeholder NPS PDFs, web text only).
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Two-story side-gable massing, bracketed cornice and front gable attempt the 1901 remodel; coordinate convergence supports identity. But front is an assumed 5-bay rhythm with centre door overlapping centre window, rear/side elevations token, and main rect 192 m2 underfills the 234.2 m2 footprint (porch slabs make up the difference only in plan). White/grey palette is a guess.

## Regression / detail check
Openings regular; front-gable overlay is the main silhouette risk (floating/intersecting geometry vs a true cross-gable). Needs nomination photo to verify porch extent, gable treatment and colours.

## Re-judge RJ3 (stage-5, independent — not the sculptor/fixer)
Final scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Bay count, colours and end chimneys are inferred with no photo viewed (identity assumptive nearest on Main St, coordinate convergence only), the c.1850 smokehouse is still omitted, and the shingled front cross-gable reads in render as a small dormer-like triangle on the roof slope rather than a full front gable.
footprintProblem: one-of-several
Critique: Stage-5 fix verified in sculpt.py and render: wraparound porch rebuilt with deck, sloped front+east roofs, posts with capitals (none blocking centre door), railing with entrance gap; centre ground window/door collision gone; east-upper and west-ground rows added. Main rect 192 m2 underfills the 234.2 m2 footprint, porch plan making up the difference. White frame/grey roof palette remains a guess, hence materials 3.
Regression/detail check: No regression vs stage-3; openings regular, porch detail is documented Queen Anne character, no invented signage. Chimneys/dormer-like gable are unverified silhouette detail. Below pass bar on mean.
