---
nrhp_ref: '80001295'
name: Little, Thomas K., House
state: idaho
county: canyon
city: Caldwell
address: 703 E. Belmont St.
gers_id: 114e45a0-514f-4950-b6fd-069d1fdedfbc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
identity_confidence: medium-high
lon: -116.68548065
lat: 43.6688394
eave_height_m: 4.3
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001295
sculpt: sculpt.py
anchor:
  lon: -116.68548065
  lat: 43.6688394
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065fb90b7dc2b5dc020578fa09dd545406b11514cde2b5dc0f08403c69fd54540d4e9e51ce12b5dc099ef856e9bd54540cfd32588df2b5dc0c9c1114999d5454065fb90b7dc2b5dc020578fa09dd54540
  bbox:
  - -116.6856148
  - 43.6687404
  - -116.6853465
  - 43.6689384
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001295 — Little, Thomas K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (judge fix), `stage-6.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 6. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

1.5-story balloon-frame clapboard on lava-rock foundation, shingled roof four gables + offcenter hipped section, two transomed entrances either side of three-sided bay on southwest facade, gable above bay with fishscale shingles + small double-hung sash, side gables Queen Anne decoration, rear Palladian window, circular leaded window southeast, tripartite window, dining bay, large corbelled chimney, bungaloid front porch battered pillars. Photo view from west.

## Match decision

nearest footprint dist6.9m score33.1 area214m2 rectangle 20.2x10.6m at 703 E Belmont; rejected NW neighbor 29.9m. Long axis NE-SW = depth, SW short facade + long SE side as photographed.
Anchor = footprint ring vertex-mean (-116.685480650, 43.668839400), never the NRHP point
(-116.68566777599995, 43.668856351000045). Overture 2026-12-16.0, GERS 114e45a0-514f-4950-b6fd-069d1fdedfbc v2,
score 33.1, dist 6.9m, area 214.0m2.
footprintProblem: none. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -45deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.3 m / total 7.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.9, 0.84, 1], roof [0.28, 0.24, 0.2, 1], accent [0.10, 0.14, 0.18, 1], texture wood.
Gaps: irregular plan simplified to footprint rectangle + bays; rear lean-to not separately modelled. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Hip-plus-two-gables replaced by four staggered gables (main longitudinal ridge, tall SW front gable, offset SE/NW side gables, lower rear gable); fishscale trim panel in SW gable behind its sash, circular SE window retained, rear Palladian arch with narrow flanking sashes, full open bungaloid porch flanking the three-sided bay on battered (wide-base) pillars, lava-rock foundation in dark roof material. footprintProblem: none. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Stage-6 fix (2026-12-31)

Roof mass lowered and walls raised (eave 3.8→4.3 m, total 8.0→7.0 m): full-length steep gable slab replaced by the documented central off-centre hip with lower front/side/rear gables, so the 1.5-story walls read. Bungaloid porch now wraps the SE side as photographed (deck, low roof, shingled lower wall, battered pillars) instead of a front fragment. Circular SE window rebuilt as a 9-row round disc (was plus-shaped). Wall baseColorFactor set white — texture already carries the wall colour, factor=colour squared/darkened it. footprintProblem: none. Verified no-arg `sculpt.py` run (uv); `candidate.gltf` copied to `rounds/stage-6.gltf` and byte-identical (cmp), rendered at 4 azimuths and regression-checked against stage 5. Plain sash dark glazing [0.10,0.14,0.18] retained. JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.5/3.5/2.5/4.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Four-gable Queen Anne roof, fishscale/Palladian/circular detail and full bungaloid porch reduced to hip plus two gables and a partial porch
footprintProblem: none

Final scores: 3.0/3.0/3.0/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Oversized steep roof mass buries the 1.5-story walls and the wrap bungaloid porch reads as a small front fragment
footprintProblem: none

Final scores: 3.5/3.0/3.0/4.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Four gables and central hip still merge into one broad roof slab, and fishscale/Palladian detail barely reads
footprintProblem: none
