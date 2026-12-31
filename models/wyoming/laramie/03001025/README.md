---
nrhp_ref: '03001025'
name: Texas Oil Company
state: wyoming
county: Laramie
city: Cheyenne
address: 1122 W. 23rd St.
gers_id: c701dc61-4c18-4982-9a14-406b28923812
status: finished
held_reason: null
footprint_problem: one-of-several
footprint_evidence: 'two footprints modelled together: east c701dc61-4c18-4982-9a14-406b28923812
  v2 (dist 2.3 m, 118.6 m2, approx 10.9x10.8 m vs documented 36x37 ft) and west 910430bd-7314-4470-a448-b8380a6a6b0e
  v2 named ''Texas Oil Company'' (79.9 m2, approx 8.9x9.0 m vs 28x30 ft), centres
  approx 50 m apart; anchor is the mean of all ring vertices of both footprints'
lon: -104.8302033
lat: 41.1350761
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001025
sculpt: sculpt.py
anchor:
  lon: -104.8302033
  lat: 41.1350761
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000005000000387c1c171f355ac03d23b6604e9144401af3df281e355ac0b6d5517a4b91444027a7d13f1c355ac03824ffdd4c9144407ad0a22d1d355ac0bf7163c44f914440387c1c171f355ac03d23b6604e914440
  bbox:
  - -104.8305416
  - 41.1349166
  - -104.8298492
  - 41.1352468
publishable: true
gers_ids:
- c701dc61-4c18-4982-9a14-406b28923812
- 910430bd-7314-4470-a448-b8380a6a6b0e
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001025 - Texas Oil Company

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Two contributing front-gabled two-story brick buildings: west Building 1 (28x30 ft) with straddle-ridge chimney, south loading dock and entry, east entrances, covered west bays under a faded Texaco signboard; east Building 2 (36x37 ft) with corbeled cornice/parapet, matching sliding doors and 6-over-6 upper windows south/north, four east 4-light windows under a large Texaco signboard. Sign lettering abstracted as panels.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[03001025]: two footprints modelled together: east c701dc61-4c18-4982-9a14-406b28923812 v2 (dist 2.3 m, 118.6 m2, approx 10.9x10.8 m vs documented 36x37 ft) and west 910430bd-7314-4470-a448-b8380a6a6b0e v2 named 'Texas Oil Company' (79.9 m2, approx 8.9x9.0 m vs 28x30 ft), centres approx 50 m apart; anchor is the mean of all ring vertices of both footprints. footprintProblem: `one-of-several`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: both front-gabled buildings with tar/gravel roofs and west chimney. 2 Openings: sliding doors, upper windows, east/west small windows, west entry/dock/steps. 3 Materials: corbeled cornice bands, base bands, Texaco signboard panels, dock rail. Brick texture carries the red-brick colour.

## Palette / heights

Two contributing front-gabled brick buildings modelled together; eaves 5.8/6.2 m and ridges 7.8/8.4 m estimated from photos; pending judge (see README).

## Gaps / unmodelled complex members

Both contributing buildings modelled (not partial); removed oil tanks/pump house and fences not modelled, sign lettering abstracted. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 03001025 Texas Oil Company

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against the nomination Section 7 text and photos in the
shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 1122 W. 23rd St., Cheyenne, Laramie County, Wyoming.
  East building GERS `c701dc61-4c18-4982-9a14-406b28923812` v2; west
  building GERS `910430bd-7314-4470-a448-b8380a6a6b0e` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001025.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001025.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/03001025
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `2eaa7d7280bc523ad84ed64d317a6bc40a1cc5fc54670c51185ddb05d6cb7b06`).
- footprintProblem: `one-of-several` — both contributing buildings are
  modelled together, so this is not a partial model: east approx.
  10.9 × 10.8 m against the documented 36 × 37 ft, west approx. 8.9 × 9.0 m
  against 28 × 30 ft, centres approx. 50 m apart as in the photos.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.7** |

Verdict: **PASS** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: a below-bar model would still ship with
quality noted; this one clears the bar.

## Reasoning

Both front-gabled two-story brick buildings are present at the right sizes
and separation, with the west building's straddle-ridge chimney, south
loading dock and entry, and the east building's matching sliding doors with
6-over-6 windows above on south/north, four east 4-light windows and large
signboard panels on both buildings. Openings are regular, nothing was added
without evidence, and the silhouette (gable fronts, chimney) matches the
photos (regression/detail pass clean). Sign lettering is abstracted, as
accepted; removed oil tanks/pump house are correctly absent.

**Largest discrepancy:** the intricate corbeled brick cornice/parapet that
encircles the east building (and runs on the west) is rendered as a plain
light trim band, which reads as a painted stripe rather than brick
corbeling and slightly changes both buildings' eave character.

**Fixes for a later round (optional, not blocking):** make the cornice band
brick-coloured with a stepped corbel profile; complete the west building's
L-shaped dock around the southeast corner; add the east building's sealed
west entrance with its surviving cement lintel.
