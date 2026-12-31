---
nrhp_ref: 80000320
name: Little Red School House 1835 District No. 7
state: new-hampshire
county: sullivan
city: Newport
address: S of Newport on NH 10
gers_id: db7d0478-9c38-4ed1-a87c-d96864b5767c
overture_version: 1
status: finished
held_reason: null
lon: -72.1680605
lat: 43.33568755
eave_height_m: 3.6
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000320
sculpt: sculpt.py
anchor:
  lon: -72.1680605
  lat: 43.33568755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9a55714c00a52c01c60e63bf8aa4540af68290fc10a52c01555bfd2f9aa454013fa4fedc20a52c0878ca262f7aa45403e377ef2c10a52c08e97c9cbf5aa4540d9a55714c00a52c01c60e63bf8aa4540
  bbox:
  - -72.1681474
  - 43.3356261
  - -72.1679736
  - 43.335749
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000320 — Little Red School House 1835 District No. 7

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (nearest <=25m).

## Evidence (Section 7 read; Photos PDF viewed)

1835 District No.7 one-room schoolhouse, 1.5-story gable-roofed, fieldstone foundation, entrance on one gabled end, two windows on each of other three walls with 12/8 sash, coved ceiling/stove chimney inside, flagpole and single folding shutters added, District No.7-1835 sign (lettering not modelled). Photo viewed: dark red walls, white trim/shutters, stone foundation, snow roof.

## Match decision

Chosen db7d0478 nearest (8.4m,88.8m2,12.4x7.2m) south of Newport on NH 10; size/form match one-room schoolhouse, larger 040cca95/64ebdc02 are neighbouring houses. Assumptive nearest <=25m, identity_held.
Chosen GERS `db7d0478-9c38-4ed1-a87c-d96864b5767c` v1, score 31.6, dist 8.4 m, area 88.8 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.1680605, 43.33568755), never the NRHP point (-72.16793910699994, 43.33578610400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 42°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 3.6 m / total 5.7 m. Eave 3.6m/ridge 5.7m from 1.5-story one-room form and photo proportions.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.

5. Fix round (stage-5, after HELD judge verdict): darkened the fieldstone foundation band (roof-grey, was light accent), added the District No.7 sign board over the gabled-end entrance (lettering not modelled), white corner boards, and shrank the stove chimney. Identity remains nearest-footprint assumptive.

## Judge reviews

# Judge review — 80000320 Little Red School House 1835 District No. 7
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Darken the fieldstone foundation band and add the District No.7 sign board (lettering optional); identity is nearest-footprint assumptive.
footprintProblem: unsure-match

One-room gable schoolhouse, entrance on gabled end, two windows on each other wall, folding shutters and flagpole match Section 7/photo.
Dark red walls with white trim correct; roof grey is plausible under snow photo.
Foundation band renders light, opposite the dark fieldstone base; chimney placement/size approximate.
12.4x7.2 m footprint is house-sized for a schoolhouse; neighbouring larger houses rejected, but match unconfirmed.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Identity remains nearest-footprint assumptive; confirm match before raising footprint fit.
footprintProblem: unsure-match
Dark fieldstone foundation, District No.7 sign board over gabled-end entrance, white corner boards and smaller stove chimney fix prior defects.
Entrance/two-windows-per-wall rhythm, shutters and flagpole stay regular; no regression. Improvement 3.40→3.80.
