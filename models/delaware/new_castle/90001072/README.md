---
nrhp_ref: '90001072'
name: White Hall
state: delaware
county: new_castle
city: Bear
address: 130 Michael Ln.
gers_id: 027e1e1f-d460-48b7-9ca0-02aca7b71961
overture_version: 2
status: finished
lon: -75.72125254166666
lat: 39.57343240833333
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001072
anchor:
  lon: -75.72125254166666
  lat: 39.57343240833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000568ad3ff28ee52c05e3b623e6ac943408567f8052aee52c0a6a5a8e969c94340e52a16bf29ee52c049f1965066c943406d9857642aee52c001fd193966c94340d38e76372aee52c002d53f8864c94340f106e28629ee52c0207821c264c943403ed23b7029ee52c0f1df17f263c943402191b6f127ee52c09d3de13664c943407aab09fd27ee52c06195c10765c94340e02efb7527ee52c03744262a65c943407b38dca227ee52c084efa25467c943405617a6a528ee52c07889a02067c94340568ad3ff28ee52c05e3b623e6ac94340
  bbox:
  - -75.7213374
  - 39.5733626
  - -75.7211585
  - 39.5735548
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 4.5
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

# 90001072 — White Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

- "frame, gable-roofed, two-story building with a symmetrical five-bay facade and a two-and-one half story rear wing that creates a \"T\" configuration"
- Main block "Measuring roughly 40' x 20' ... five-bay, center hall, single pile plan with a 6' hypen in the rear"; "shed-roofed porch with a bracketed cornice and four square columns shelters the three center bays"; "roof is a low-pitched gable with a corrugated metal covering. A brick interior end chimney rises from each endwall."
- Original section "brick foundation measuring approximately 16' by 20'"; half-story "windows at this level have three-over-six light sash".
- Photos ph03 facade, ph05 porch/cornice detail, ph07 double door, ph09 side (rear wing left, main right), ph11 oblique rear. Outbuildings ph21-25 not modelled.

## Match decision

Top candidate chosen: exact Overture name 'White Hall', score 56.5, dist 8.5 m, area 186.7 m2. Footprint T + center porch protrusion matches text/photos; footprint main block (14.5x7.4 m in frame) is larger than text 40x20 ft, so model is footprint-rooted and bays spaced accordingly. Identity confident.
Chosen GERS 027e1e1f-d460-48b7-9ca0-02aca7b71961 v2, score 56.5, dist 8.5 m,
area 186.7 m2, Overture height 4.7046356201171875, name 'White Hall',
evidence ['dist 8.5m', "name-sim 1.00 'White Hall'"]. NRHP point [-75.72126327899997, 39.573286360000054] (never the anchor).
Anchor = footprint ring vertex-mean (-75.72125254166666, 39.57343240833333), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.0 m. Main eave 6.2/ridge 7.9m low-pitched per ph03; rear wing eave 6.6/ridge 8.4, chimneys 9.0. Overture height 4.70m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Footprint oversize vs text dims; rear-wing internal phase split not modelled; porch columns round approx of square; unseen rear/main north openings follow bay rhythm.

## Judge reviews

# Judge — 90001072 (separate critical judge NJ32, did not sculpt)

Final scores: 3.0/4.0/3.5/4.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Rear wing is footprint-stretched long/tall and dominates the lower-pitched main block, which is also oversize vs the text 40x20 ft.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Materials judged from sculpt.py palette/texture, not renderer wall default. Evidence: README, sculpt.py, candidate render, nomination text/photos in cache-NC31.

Identity confident: exact Overture name 'White Hall', T-plan plus center porch protrusion matches nomination. Five-bay facade, double door, four-column shed porch, brackets and end chimneys are present; openings regular and counts correct. Materials judged by palette/texture (white weatherboard, grey metal roof), not the renderer's tan wall default; brick chimneys wrongly use wall material. Footprint shape is right but larger than documented dims, hence too-big at 3.5.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
