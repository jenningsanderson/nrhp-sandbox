---
nrhp_ref: '85001898'
name: Simpson County Courthouse
state: mississippi
county: simpson
city: Mendenhall
address: Courthouse Square
gers_id: 5498b1fa-1ba4-4f06-83b3-e4b436d1eab9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8695724
lat: 31.9628283
eave_height_m: 11.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001898
sculpt: sculpt.py
anchor:
  lon: -89.8695724
  lat: 31.9628283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000050c76306aa7756c0fd29fae879f63f40af2bc13daa7756c08eaed2dd75f63f4076e09c11a57756c01f4718ab72f63f405854c4e9a47756c0e855f88e75f63f404762388da37756c012c138b874f63f4030963325a37756c091f7054f7cf63f40ac3eb214a47756c00d2d57e47cf63f40b80375caa37756c005fc1a4982f63f40df56d526a97756c039d55a9885f63f40a9e4524ba97756c04ca8e0f082f63f40d201a491aa7756c0d44334ba83f63f40d2a2e30fab7756c0f1d7648d7af63f4050c76306aa7756c0fd29fae879f63f40
  bbox:
  - -89.8698158
  - 31.9626872
  - -89.8693326
  - 31.962976
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001898 — Simpson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Monumental three-story yellow-brick Neo-Classical courthouse, rectangular central block with porticos breaking forward on each side, quarter-round corner extrusions, central domed octagonal clock tower on square balustraded base with acorn finial, paired shallow saucer domes east/west on clerestory drums, nine-bay north/south elevations with giant-order porticos sheltering three central recessed bays/loggia, pedimented first-story window caps, combined second/attic window frames. Photo 1 (south facade) viewed.

## Match decision

Chosen GERS `5498b1fa-1ba4-4f06-83b3-e4b436d1eab9` v4, score 90.0, dist 0.0 m,
area 1045.4 m², sources Microsoft ML Buildings. Point-in-footprint score 90.0, 1,045.4m2, ~45x29m extents incl. porticos; modelled 40x25m block + porticos/tower inside extents.
Anchor = footprint ring vertex-mean (-89.8695724, 31.9628283), never the NRHP point
(-89.86957636999995, 31.962895470000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40×25 m frame (u at 166°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 11.0 m / total 19.5 m from nomination/photo
proportion. Held/identity flags: clock faces/date relief not modelled; quarter-round extrusions simplified. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Giant hip replaced by low flat/hip roof fields behind triangular portico pediments on all four sides; dome raised and pointed (cone to 19.45 m) with four clock-face discs, arched tower windows, paired corner columns, balustraded square base and acorn finial (not a stem); quarter-round corner extrusions added; loggia balustrade retained at recessed central bays; pedimented first-story caps added; block pulled to 36x22 m so porticos stay inside footprint extents. Regression/detail: nine-bay N/S rhythm retained regular; silhouette now dome-led. Date relief in tympana not modelled.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Simpson County Courthouse (85001898)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3.5
- Features: 3
- Materials/colour: 3.5
- Footprint fit: 3.5

Final scores: 3/3.5/3/3.5/3.5 = 3.30
Verdict: HELD
footprintProblem: none

Largest discrepancy: A giant grey hip roof covers the whole block and the central tower is a squat cone; Section 7/photo show a high, pointed dome with clock faces on an octagonal tower over a square balustraded base, with portico pediments breaking the roofline.

## Evidence comparison

Section 7: three-story yellow-brick Neo-Classical courthouse, porticos on each side, quarter-round corner extrusions, domed octagonal clock tower with acorn finial, paired saucer domes east/west on clerestory drums, nine-bay north/south elevations with giant-order porticos and recessed loggia, pedimented first-story caps, combined second/attic frames. Nine-bay rhythm and saucer domes are present, but quarter-round extrusions, clock faces, loggia recess/balustrade read and east/west pediments are missing or flattened, side bays are invented, and model extents (47.1x34.9 m) exceed the stated ~45x29 m footprint extents. Yellow-brick palette is right.

## Specific fix instructions

1. Rebuild the roof as low fields behind the portico pediments, raise and point the dome, add clock faces, paired corner columns and the acorn finial (not a stem).
2. Add quarter-round corner extrusions and recess the central loggia bays; pull porticos/extents back inside the footprint.

## Regression / detail pass

Bay rhythm on north/south is regular and documented; silhouette fails at dome profile and roof mass, the building's identifying features.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Dome is still a squat cone against the tall pointed clock dome in the photo, quarter-round corners read as full-height silos, and the roof is a flat grey field; portico pediments/clock faces/loggia now present.
footprintProblem: none

Regression/detail pass: Stage-5 vs stage-3: giant hip removed, nine-bay rhythm retained regular; silhouette improved at pediments, regressed at corner-cylinder scale.
