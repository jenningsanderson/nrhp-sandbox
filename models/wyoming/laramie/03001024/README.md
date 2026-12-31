---
nrhp_ref: '03001024'
name: Cheyenne Flour Milling Company
state: wyoming
county: Laramie
city: Cheyenne
address: 810-814 W. 23rd St.
gers_id: c393ac1c-42b1-46c4-9647-5e0eeabe6480
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate c393ac1c-42b1-46c4-9647-5e0eeabe6480 v2 named 'Cheyenne
  Flour Milling Company' (OSM+Microsoft ML, dist 3.1 m, 468.0 m2, score 61.9); L-shaped
  outline west strip approx 11.7x32.8 m plus east strip 16.8x4.9 m matches documented
  32 ft width, 110 ft combined length and 54 ft of east additions
lon: -104.8269863
lat: 41.1363502
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001024
sculpt: sculpt.py
anchor:
  lon: -104.8269863
  lat: 41.1363502
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000007000000fdaab761ef345ac039d219187991444079c3c771f1345ac0c9923996779144400feb32a1ee345ac0f7ed7fdb6e914440004dce9ae9345ac0b4d8dc87729144400bf8eb04ea345ac0c5b35fd27391444069ddabfbec345ac0e4480ca771914440fdaab761ef345ac039d2191879914440
  bbox:
  - -104.8272366
  - 41.1361956
  - -104.8267581
  - 41.136508
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001024 - Cheyenne Flour Milling Company

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Original one-story brick warehouse (40x32 ft, north) with corbeled indented panels and sealed bays, two-story 1927 south addition (70x32 ft) with stepped parapet, dark-brick watertable/story band/cornice, centered garage door flanked by paired 6-over-6 windows on both stories, painted signboard (lettering abstracted), west/east freight bays and loading docks/canopy, plus east one-story cement-block addition (38x14 ft) and brick office (16x14 ft) with chimney and multi-light window banks.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[03001024]: top candidate c393ac1c-42b1-46c4-9647-5e0eeabe6480 v2 named 'Cheyenne Flour Milling Company' (OSM+Microsoft ML, dist 3.1 m, 468.0 m2, score 61.9); L-shaped outline west strip approx 11.7x32.8 m plus east strip 16.8x4.9 m matches documented 32 ft width, 110 ft combined length and 54 ft of east additions. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: two-story south block, one-story north block, east cement-block and brick-office additions, flat roofs. 2 Openings: south garage door and paired windows, freight bays, docks and east canopy, addition windows/doors. 3 Materials: dark-brick south bands, stepped parapet, signboard panels, parapet bands and corbel frames. Brick texture carries the red-brick colour.

## Palette / heights

Two-story 1927 south portion plus one-story north original and east additions; eave 7.6 m estimated from photos, parapet/chimney 8.2 m; pending judge (see README).

## Gaps / unmodelled complex members

All footprint components modelled; painted sign lettering abstracted, fence/yard not modelled. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 03001024 Cheyenne Flour Milling Company

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against the nomination Section 7 text and photos in the
shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 810-814 W. 23rd St., Cheyenne, Laramie County, Wyoming.
  GERS `c393ac1c-42b1-46c4-9647-5e0eeabe6480` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001024.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001024.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/03001024
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `e0fe6feb7fd6746d52504f9d37a8411d288f81ad831bb965c9c5846997b46ca5`).
- footprintProblem: `none` — named footprint; L-shaped outline (west strip
  approx. 11.7 × 32.8 m, east strip approx. 16.8 × 4.9 m) matches the
  documented 32 ft width, 110 ft combined north–south length and 54 ft of
  east additions, and every footprint component is modelled.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.5** |

Verdict: **PASS** (borderline, exactly at the bar) — bar is mean ≥ 3.5, no
category < 3, footprint fit ≥ 3. Ship-everything applies regardless: a
below-bar model would still ship with quality noted.

## Reasoning

The two-story 1927 south block, one-story original north block, east
cement-block addition and brick office with chimney are all present at the
right relative heights; the south facade has its centered garage door,
paired 6-over-6 windows on both stories, basement windows, dark-brick bands
and stepped parapet; west/east freight bays, sealed middle bays, docks and
the east canopy are in place. Bay rhythm is regular and no complexity was
added without evidence (regression/detail pass clean).

**Largest discrepancy:** the three west painted signs render as oversized
solid black rectangles that dominate the west elevation far more than the
white-on-black sign panels in the photos, while the corbeled indented panels
of the original north block are only weakly suggested by thin trim strips —
together these flatten the building's most distinctive surface detail.
Sign lettering is abstracted, as accepted.

**Fixes for a later round:** shrink and lighten the west sign panels toward
the photographed proportions; give the north block's indented panels real
recessed faces with a corbel course; make the south stepped parapet and
dark-brick cornice read more strongly from the street.
