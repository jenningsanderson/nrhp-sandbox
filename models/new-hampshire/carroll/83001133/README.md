---
nrhp_ref: 83001133
name: Wakefield House
state: new-hampshire
county: carroll
city: Wakefield
address: NH 153
gers_id: 85c611ec-f263-4c29-a0a9-9f969f331e0c
overture_version: 4
status: finished
held_reason: null
lon: -71.02885026666667
lat: 43.56816846666667
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001133
sculpt: sculpt.py
anchor:
  lon: -71.02885026666667
  lat: 43.56816846666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002cd8463cd9c151c0dbb1c7fabcc84540f0744243dac151c001c864ccb8c845406dc7d45dd9c151c007431d56b8c845408bf7883dd9c151c0244223d8b8c84540bb3c4272d7c151c09c78bdeab7c84540da6f928bd6c151c059631a97bbc845402cd8463cd9c151c0dbb1c7fabcc84540
  bbox:
  - -71.0289467
  - 43.5681127
  - -71.0287198
  - 43.5682672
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
  sculptor_agent: ae25bf2c-0de0-415d-93f9-b3c1233f7b59
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001133 — Wakefield House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF page 1 viewed)

Rectangular frame dwelling 2.5 stories, split granite foundation, clapboard, five-bay facade, gable roof, chimneys at each end piercing ridge, 1.5-story rear wing to gable two-car garage with loft, single-flue wing chimney; two-leaf mid-19th-c door, one-story piazza across front square columns simple architrave, 6/6 sash backband casings, fully developed cornice, end elevations two windows each story, cornice across gable ends forming pediments with two narrow attic windows, asphalt shingles. Barn/carriage shed south not modelled (matched building only). Photo 1 viewed: white, piazza hip/shed roof, paired upper windows, end chimneys.

## Match decision

assumptive identity_held: nearest unnamed 85c611ec 193m2 at 22.6m (<=25m); rejected e1fee1a6 Wakefield Public Library (that is 83001132) and 4410ee6d 245m2 at 26.8m (likely barn/secondary). Chosen GERS `85c611ec-f263-4c29-a0a9-9f969f331e0c` v4, score 17.4,
dist 22.6 m, area 193 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.02885026666667, 43.56816846666667), never the NRHP point [-71.02845005899997, 43.56828078600006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -19.5°),
   roof/tower massing per nomination (see sculpt.py comments for dimensions).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination form,
stated dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 83001133 Wakefield House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Verify assumptive identity; complete rear wing to garage with loft
footprintProblem: unsure-match
Five-bay facade, full piazza on square columns, paired upper windows, end chimneys and attic pediment pair match photo.
Rear 1.5-story wing/garage is truncated to a small block.
Nearest-footprint identity accepted provisionally after rejecting library/barn candidates.
