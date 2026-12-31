---
nrhp_ref: 00001191
name: Federal Office Building--Cheyenne
state: wyoming
county: Laramie
city: Cheyenne
address: 308 W. 21st St.
gers_id: 23b092c9-5bbd-49c2-83f3-4c4414498144
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 23b092c9-5bbd-49c2-83f3-4c4414498144 v2 named 'Federal
  Office Building' (OSM+Microsoft ML, point-in-footprint, dist 0.0 m, 683.6 m2, height
  12.09 m, score 110.9); outline main block approx 39.6x16.4 m plus east stair protrusion
  against documented 38.7x15.2 m
lon: -104.8198077
lat: 41.1368177
eave_height_m: 12.6
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001191
sculpt: sculpt.py
anchor:
  lon: -104.8198077
  lat: 41.1368177
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000007000000707e1efe75345ac00831e1e187914440d82d02637d345ac03480b74082914440afe29ef87b345ac0bfd18e1b7e91444000f7860c75345ac0e195c91583914440dcd8ec4875345ac08173ebda839144403524eeb174345ac0c2be9d4484914440707e1efe75345ac00831e1e187914440
  bbox:
  - -104.820153
  - 41.136661
  - -104.8196225
  - 41.1369593
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001191 - Federal Office Building--Cheyenne

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Four story plus basement buff-brick federal building, approx 127x50 ft, flat roof, limestone base and cornices; nine bays north/south and three east/west in the first three stories with vertical metal 3-over-3 window bays, decorative spandrel panels (federal eagle panel over the south entry, abstracted as a panel with no lettering), continuous limestone cornice and frieze above the third story, 1937 fourth story with paired 2-over-1 casements, 1974 east stairwell addition, brick elevator penthouse and northwest chimney. South entry has limestone Doric pilasters, entablature and granite steps.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[00001191]: top candidate 23b092c9-5bbd-49c2-83f3-4c4414498144 v2 named 'Federal Office Building' (OSM+Microsoft ML, point-in-footprint, dist 0.0 m, 683.6 m2, height 12.09 m, score 110.9); outline main block approx 39.6x16.4 m plus east stair protrusion against documented 38.7x15.2 m. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main block, east stair addition, elevator penthouse, NW chimney, flat roofs. 2 Openings: nine-bay south/north facades over three stories plus paired fourth-story casements, three-bay ends, south entry with steps, basement windows. 3 Materials: limestone base band, third-story cornice/frieze, top cornice, spandrel panels, entry pilasters and entablature. Brick texture carries the buff-brick colour.

## Palette / heights

Four stories plus basement, documented approx 127x50 ft; eave 12.6 m estimated from photos and Overture height 12.09 m, chimney 16.0 m; pending judge (see README).

## Gaps / unmodelled complex members

Single-building listing; inscription/eagle lettering abstracted; north enclosed entry/ramp and site walls/lawns not modelled. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 00001191 Federal Office Building--Cheyenne

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against the nomination Section 7 text and photos in the
shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 308 W. 21st St., Cheyenne, Laramie County, Wyoming.
  GERS `23b092c9-5bbd-49c2-83f3-4c4414498144` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001191.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001191.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/00001191
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `11ace51a6ef0690b9968d0c7307272c8f301dd3074e8e952e7a56b25961b3802`).
- footprintProblem: `none` — named footprint, point-in-footprint, main block
  approx. 39.6 × 16.4 m plus east stair protrusion against the documented
  approx. 127 × 50 ft (38.7 × 15.2 m); the modest oversize is consistent
  across the plan and does not change the building's identity.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.8** |

Verdict: **PASS** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: a below-bar model would still ship with
quality noted; this one clears the bar.

## Reasoning

Four stories plus basement, flat roof, nine-bay north/south and three-bay
east/west rhythm, paired fourth-story casements, limestone base, third-story
cornice/frieze and top cornice, south entry with pilasters, entablature and
steps, east stair addition, elevator penthouse and northwest chimney are all
present and in the right places; bay regularity is preserved with no
complexity added without evidence (regression/detail pass clean).

**Largest discrepancy:** the decorative spandrel panels between stories read
only as thin trim strips, so the vertical window bays look like continuous
dark slots rather than the light-panelled bays in the photos; the elevator
penthouse is also a plain oversimplified block without its 3-over-5 metal
casements, and the buff brick renders darker/taupe than the pale buff in the
photos.

**Fixes for a later round (optional, not blocking):** give the spandrel
panels real light limestone faces between floors; add the penthouse
casements and step its massing; lighten the buff-brick palette; sharpen the
east stair addition's fenestration against the northeast photo.
