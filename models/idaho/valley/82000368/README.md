---
nrhp_ref: '82000368'
name: Laituri, Gust, Homestead
state: idaho
county: valley
city: Lake Fork
address: NE of Lake Fork off Pearson Rd.
gers_id: dad6b351-1d38-499c-b2b8-270e334a5c77
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.07917219999999
lat: 44.8611552
eave_height_m: 2.9
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000368
sculpt: sculpt.py
anchor:
  lon: -116.07917219999999
  lat: 44.8611552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df3312a111055dc03cf71e2e396e464092ca147310055dc03cf71e2e396e464092ca147310055dc0db8651103c6e4640df3312a111055dc0db8651103c6e4640df3312a111055dc03cf71e2e396e4640
  bbox:
  - -116.079201
  - 44.86112
  - -116.079129
  - 44.861208
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000368 — Laituri, Gust, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

Hewn-log home approx. 16x30 ft, fourteen logs high, board gables (horizontal milled boards), door on south end, windows on west and north walls, attic door in south gable, east wall cut away for garage use, rock foundation, corrugated-metal roof. Photo: steep metal gable, south gable door with attic door above, boarded west windows, protruding partition ends.

## Match decision

REJECTED top candidate (score 39.1, 281.6 m2, 20x15.4 m merged/modern block at 0.9 m) as wrong building on documented-size evidence. Chosen second candidate score 29.9, dist 10.1 m, area 55.3 m2, 5.7x9.7 m vs documented 4.9x9.1 m, long axis N-S matching south-end door. Assumptive match, flagged.
Anchor = footprint ring vertex-mean (-116.07917219999999, 44.8611552), never the NRHP point
(-116.07902367299994, 44.861067743000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.7x9.7 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 2.9 m / total 5.7 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.4, 0.3, 0.21, 1], roof [0.58, 0.57, 0.54, 1], accent [0.3, 0.22, 0.15, 1], texture log.
Gaps: East wall cut away historically; modelled closed as original form. Window count west from photo. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Documented 16x30 ft (4.9x9.1 m) house inset in assumptive outline; east wall cut away for garage use -- open east side with corner/partition posts, header beam, floor slab and hewn-log partition visible; board gables distinguished in lighter accent, log-course bands, plain dark sash. Unsure-match cap stands. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 82000368 — Laituri, Gust, Homestead

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity rests on a second-choice assumptive match after rejecting the top merged block; east wall is modelled closed although Section 7/photo record it cut away for garage use.
footprintProblem: unsure-match — chosen score 29.9 (<34) at 10.1m, 5.7x9.7m vs documented ~16x30ft (4.9x9.1m); assumptive cap footprint<=2

Otherwise strong: steep metal gable, south-end door with attic door above, two west and one north window, corner/partition protrusions and log/metal palette match photo and text in all rotations; board gables are not distinguished from log walls.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: East wall now cut away for garage use (open side, posts/header, slab, visible hewn-log partition) with board gables distinguished and log bands, matching text/photo; identity still rests on the second-choice assumptive match after rejecting the top merged block.
footprintProblem: unsure-match — chosen score 29.9 (<34) at 10.1 m, 5.7x9.7 m outline vs documented ~16x30 ft (4.9x9.1 m) inset; unsure cap footprint<=2
Regression: No regression vs stage-3 (4/4/3/3/2): features improved, unsure cap unchanged.
