---
nrhp_ref: '72001439'
name: Luce Hall
state: rhode-island
county: Newport
city: Newport
address: US Naval War College, Coasters Harbor Island
gers_id: 9b4e2ad3-3fd0-44c3-87a9-53eee56c7eb8
overture_version: 1
status: finished
lon: -71.3296134
lat: 41.5074314
eave_height_m: 11.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001439
sculpt: sculpt.py
anchor:
  lon: -71.3296134
  lat: 41.5074314
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000002f0384c517d551c0c44e67ddf5c04440743ee1911dd551c0f3d203d5f5c04440df7e0a911dd551c03bfbca83f4c044404abf33901dd551c0e387ef69f3c04440eb9ff18e1dd551c013888d68f1c04440aa8889bc1bd551c0d2c6116bf1c0444000dea74f17d551c079c3c771f1c0444026c632fd12d551c01fc07d78f1c04440f15c84ce10d551c073bed87bf1c044407afb73d110d551c0be4978e7f5c04440a7ddf98f16d551c0590e3edef5c044402f0384c517d551c0c44e67ddf5c04440
  bbox:
  - -71.3299298
  - 41.5073672
  - -71.3291508
  - 41.5075044
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72001439 — Luce Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Completed 1892, timber/brick outer walls rock-faced granite ashlar, slate roofs, 210ft long 57ft deep, high basement plus two-and-one-half storeys and garrets, main front south; long oblong, centre section 13 bays widest capped by slightly truncated gable with slight gabled central projection, principal entrance under pedimented wooden porch with Tuscan columns up stone steps; terminal pavilions four bays hip-roofed with central gabled subsidiary entrances/porches; Flemish stepped-stone gables (three south, one north); low shed dormers all around; octagonal glazed cupola with high ogee roof at middle of centre range.

## Match decision

Chosen 9b4e2ad3 v1 score115.0 point-in-footprint name-sim 1.00 'Luce Hall' area956m2, 64m length matches documented 210ft. Confident.
Chosen GERS 9b4e2ad3-3fd0-44c3-87a9-53eee56c7eb8 (Overture version 1).
Anchor = footprint ring vertex-mean (-71.32961345, 41.50743137), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 11.0m / total 17.5m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Judge reviews

# Judge review — 72001439 Luce Hall

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/72001439-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.5/3/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: signature Flemish stepped gables and the octagonal ogee cupola are present but far too squat — the cupola renders as a small black drum vs the tall glazed ogee cupola in the south-front photo
footprintProblem: none

## Identity / match assessment

Confident: named 'Luce Hall' footprint, score 115, point-in-footprint,
name-sim 1.00. I verified footprint 968 m2, 64.9x15.2 m bbox, matching
documented 210x57 ft (64x17.4 m). No identity concern.

## Per-category justification

- Massing/roof 3.5/5: long oblong, centre range plus terminal
  pavilions, slate roof, high basement band; pavilions are not
  distinctly wider/hipped enough and the whole reads low against the
  steep-roofed photo.
- Openings/bays 3.5/5: south front bay rhythm (13-bay centre, 4-bay
  pavilions) and regular north fenestration are right; shed dormers
  present but tiny.
- Features 3/5: three south Flemish gables, central and subsidiary
  porches with steps all present; gables too low, cupola squat/black
  with a conical cap instead of a tall glazed octagon with high ogee
  roof, and the north Flemish gable is not legible.
- Materials/color 3.5/5: rock-faced granite brown-grey and dark slate
  are correct in family; stone could be lighter as photographed.
- Footprint fit 4.5/5: named footprint, documented dimensions match;
  model fills it without inset or overflow.

## Fix list (next round, largest first)

1. Raise and lighten the cupola: glazed octagonal drum, high ogee cap.
2. Raise the three south (and one north) Flemish stepped gables to the
   photographed height.
3. Differentiate terminal pavilions (width/hip) and enlarge shed
   dormers.
