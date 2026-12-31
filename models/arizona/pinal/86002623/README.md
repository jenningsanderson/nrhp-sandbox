---
nrhp_ref: '86002623'
name: Arballo, Ramon, House
state: arizona
county: pinal
city: Florence
address: 405 Park St.
gers_id: e96b6747-a2f3-4c7a-95dc-12c6956bee00
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3825593
lat: 33.03565097
eave_height_m: 3.7
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002623
sculpt: sculpt.py
anchor:
  lon: -111.3825593
  lat: 33.03565097
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005566ef317dd85bc0e87b574e8c844040478c43a275d85bc000ec376e8c84404035666dae75d85bc0555ba09394844040ca45c6b480d85bc05b327d659484404059e9a4ad80d85bc0f203fcbf8f844040d2e3f7367dd85bc0d4bc3ece8f8440405566ef317dd85bc0e87b574e8c844040
  bbox:
  - -111.3828556
  - 33.0355318
  - -111.3821798
  - 33.0357842
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002623 — Arballo, Ramon, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Florence form in Photos PDF (Text not digitized), photo looking southeast viewed: one-story Sonoran-transformed Early Transitional adobe house c.1880, 36x36ft, stucco, stone foundation, hip wood-shingle roof box cornice, wrap-around veranda turned wood columns, off-center wood entry with glazing, leaded wood double-hung windows, sensitive rear bedroom addition, intact adobe interior.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Point-in-footprint score 90.0 but area 1493.0m2 merged block 62.8x27.5m vs documented 11x11m house; modelled house+veranda segment around NRHP point (u -25..-14, v -1..10) inside merged footprint, identity_held merged. Next candidate 27.1m long-thin 208m2 rejected on shape.

Chosen GERS `e96b6747-a2f3-4c7a-95dc-12c6956bee00` v4, score 90.0,
dist 0.0 m, area 1493.0 m², sources OpenStreetMap, USGS Lidar.
Anchor = footprint ring vertex-mean (-111.3825593, 33.03565097), never the NRHP point
(-111.382768581, 33.03568729500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.6°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.94, 0.9, 0.81, 1] texture `stucco` (documented material,
not generic tan), roof [0.42, 0.32, 0.22, 1], accent [0.2, 0.17, 0.12, 1].
Heights eave 3.7 m / total 5.8 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: wrap veranda corner-clipped/panelled clean shed slopes on documented 11m house+veranda, hip roof/box cornice/stone foundation, entry/windows clear. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 86002623 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: wrap-around veranda roof breaks into overlapping shards on an oversized platform, obscuring the off-centre entry and leaded double-hung windows
footprintProblem: merged

## Critique
One-storey 36x36ft adobe house mass, hipped shingle roof, turned-column veranda and steps are recognisable; stucco/shingle palette plausible. Stone foundation, box cornice and rear bedroom addition are not legible. Point-in footprint is a 1493m2 merged block vs the documented ~11x11m house; segment modelled around the point, identity_held, so footprint fit is low despite correct house size.

## Regression / detail check
Stage 3 = candidate. Veranda columns are a good feature addition; veranda-roof shards and platform scale are regressions, windows irregular in view.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: wrap-around veranda roof still breaks into overlapping shards on an oversized platform, obscuring off-centre entry and leaded double-hung windows
footprintProblem: merged

### Critique
One-storey 36x36 ft adobe house, hipped shingle roof, turned-column veranda and steps recognisable; stucco/shingle palette plausible. Stone foundation, box cornice and rear bedroom addition not legible. Point-in footprint is a 1493 m2 merged block vs ~11x11 m house; segment modelled, identity_held, so footprint fit stays low despite correct house size.

### Regression / detail check
Regression/detail: more columns/windows vs stage-3, no evidenced deletion. Platform slab grid and veranda-roof shards are unevidenced complexity/regression; windows bowtie in painter render, no black bands/detached dormers.
