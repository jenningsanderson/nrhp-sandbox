---
nrhp_ref: '90001714'
name: Hersey--Duncan House
state: delaware
county: new_castle
city: Wilmington
address: 2116 Duncan Rd., Mill Creek Hundred
gers_id: 3cc332bb-8946-4871-a307-fd00543774a4
overture_version: 2
status: finished
lon: -75.64075168888888
lat: 39.73500736111111
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001714
anchor:
  lon: -75.64075168888888
  lat: 39.73500736111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000069beef8403e952c0ca68893a18de4340fe66bd7303e952c0e92b483316de4340e167b7f102e952c01ee3e54416de43407c1574d602e952c085ce6bec12de43407ca2467c02e952c0209331e312de4340dbaa7f6b02e952c0eccd5e6c10de43409ad5969501e952c05d41898510de43400b1baf8a01e952c0d5edec2b0fde4340e8eb432800e952c0a56950340fde4340dc0f786000e952c01369763815de4340cab8f30e01e952c0ddb1d82615de4340cab8f30e01e952c001e4dfc215de4340471c57c801e952c030687cba15de4340585936ce01e952c0d7a6b1bd16de4340887e124402e952c0d7a6b1bd16de4340887e124402e952c012a5bdc117de43401c0d3be702e952c0ac6983b817de43401c0d3be702e952c0d09b8a5418de434069beef8403e952c0ca68893a18de4340
  bbox:
  - -75.6408398
  - 39.734838
  - -75.6406346
  - 39.7351175
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001714 — Hersey--Duncan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

- "two-story, five-bay, center passage plan with two-story, stone, rear kitchen wing that creates an ell"
- "stuccoed frame, one-story, gable-roof kitchen was added to the north endwall of the main block circa 1950"; "in the 1930's, a two-story frame wing was added to the south side of the nineteenth century rear kitchen wing"
- "facade features a 3/5 length porch with a slate floor, four wood chamfered posts and a shed roof"; "four 9/9 windows on the first floor and five 9/9 windows on the second floor"; "no window openings on the north and south endwalls of the main block except for the two garret windows on each wall"
- Photos ph01 facade, ph03 door/porch, ph05 rear. Smokehouse/garage not modelled.

## Match decision

Top candidate chosen: exact Overture name 'Hersey-Duncan House', score 37.4, dist 27.6 m, area 301.8 m2. Next candidates are unnamed subdivision houses east/south. Identity confident by name, but footprint is merged/oversize: stepped NW excess (v>1.2, u<-4.3 in frame) likely garage/pool/smokehouse/terrace merged and is unmodelled; porch lies outside footprint east edge and is added from text/photo. Main/additions fitted to east strip and west blocks of footprint.
Chosen GERS 3cc332bb-8946-4871-a307-fd00543774a4 v2, score 37.4, dist 27.6 m,
area 301.8 m2, Overture height 4.2040696144104, name 'Hersey-Duncan House',
evidence ["name-sim 1.00 'Hersey-Duncan House'"]. NRHP point [-75.64032044299995, 39.73491253200007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.64075168888888, 39.73500736111111), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m. Main eave 6.4/ridge 8.7m from ph01 two-story stone proportions, chimneys 9.2; additions lower. Overture height 4.20m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Footprint merged/stepped NW; exact extents of rear wing vs 1930s wing inferred from footprint steps + text; stucco-vs-stone split simplified (pale trim material for additions); rear openings inferred.

## Stage 5 fix (fixer NF35, judge NJ32 HELD)
Largest discrepancy was merged/stepped footprint with unmodelled NW excess and inferred addition extents. Extended documented additions to footprint steps: rear kitchen wing north to v=3.3 (ridge 8.1, hearth chimney/windows recentred), 1930s wing south to v=-14.3 with regular west bays, and added documented rear entry porch to the 1950 addition (concrete floor, shed roof, two thin posts) filling the step NW of that addition. Remaining NW excess (garage/smokehouse, non-modelled outbuildings) and facade porch outside footprint remain honestly unmodelled/documented. Also: facade shutters (panelled 1st/louvered 2nd), alternating quoining blocks, darker stone palette, single-quad porch shed roof (was split). Render checked; rounds/stage-5.gltf byte-equal to candidate.gltf (cmp).

## Judge reviews

# Judge — 90001714 (separate critical judge NJ32, did not sculpt)

Final scores: 3.0/4.0/3.0/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Merged/stepped footprint with unmodelled NW excess and porch outside the footprint; additions' extents are inferred.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Materials judged from sculpt.py palette/texture, not renderer wall default. Evidence: README, sculpt.py, candidate render, nomination text/photos in cache-NC31.

Identity confident by exact Overture name 'Hersey-Duncan House' despite 27.6 m point distance. Facade 4+door/5 bays and garret-only endwalls are correct and regular; porch posts, cornice and chimneys present, but shutters/quoining absent and porch roof reads split in render. Palette stone (mid tan-grey, lighter than photo stone) with pale trim additions and dark asphalt roof is broadly right. Footprint fit fails the bar: merged excess unmodelled.

## Re-judge — stage 5 (independent re-judge NR28, did not sculpt or fix)

Re-judge scores: 3.5/4.0/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Merged NW footprint excess (garage/smokehouse/pool area) remains unmodelled and the facade porch lies outside the footprint; addition extents to the footprint steps are inferred.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (cmp) and rendered the candidate myself; compared against nomination text/photos in cache-NC31 and the prior JUDGE.md. Materials scored from sculpt.py palette/texture (stone WALL 0.44/0.40/0.35, dark asphalt roof, pale trim additions, dark shutters), not the flat renderer's beige walls.

Identity confident: exact Overture name 'Hersey-Duncan House' despite 27.6 m point distance. Stage-5 fix addresses the prior largest discrepancy in part: rear kitchen wing and 1930s wing extended to footprint steps with regular bays, documented rear entry porch added, so modelled volumes now cover roughly three-quarters of the footprint with the main block aligned to its east strip — footprint fit rises to the bar, though the merged NW excess and outside-footprint porch keep it from scoring higher. Facade 4+door/5 bays, garret-only endwalls, shutters, alternating quoining, cornice, four porch posts and a now single-quad porch shed roof all match text/ph01; no regression in window regularity (shutter placement slightly overlaps sash edges, quoining reads dotted at render scale — minor). Darker stone palette is closer to the photo stone than stage 3.
