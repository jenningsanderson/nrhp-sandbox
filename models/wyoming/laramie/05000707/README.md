---
nrhp_ref: '05000707'
name: Storey Gymnasium
state: wyoming
county: Laramie
city: Cheyenne
address: 2811 House Ave.
gers_id: 8ec4c009-8262-42bb-9235-14f0cf6ebb42
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 8ec4c009 v2 named 'Storey Gym' (OSM+Microsoft ML
  Buildings, 3991.6 m2, height 4.82 m = one-story components, score 109.2, point-in-footprint,
  name-sim 0.77); outline tracks the documented 180x240 ft plan with one-story perimeter
  components and rear stage
lon: -104.8186531
lat: 41.1452631
eave_height_m: 11.2
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000707
sculpt: sculpt.py
anchor:
  lon: -104.8186531
  lat: 41.1452631
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000001e0000005002f62c63345ac0c3d3d0aba69244406f2a52616c345ac049b65fe39f9244407cc49e2c6b345ac0bc4f9f2e9c9244403a3135536b345ac0f8dd19129c92444094f2ff4f6a345ac0d06adcf698924440175b52ff6a345ac0b26bd674989244405e807d746a345ac05a40b2ca96924440531a7b406a345ac018ad48f19692444083b8bc8369345ac05b8ea1ad949244400c2c369c68345ac08070f4e791924440fa3372cc68345ac08042e2c391924440831a193f68345ac0579b5a1190924440428a4b9f67345ac05120a287909244400d7a257f66345ac0f399a2128d92444055b6590666345ac094ed8d6b8d92444061acca1965345ac01756e01a8e92444014b35e0c65345ac005ebeef08d92444065236b685e345ac0737a83d492924440a6fbef775e345ac02ce22a0593924440a1e52fe35c345ac0fccd1f2e949244402fb484c65d345ac09b2f40ec96924440b894f3c55e345ac0462575029a924440f99d26335e345ac0b1efd46d9a924440ff40b96d5f345ac0f18a3b399e9244404cdb64f95f345ac0033ee4d29d92444040fcfcf760345ac05a35bee5a0924440c2ac061761345ac0a80018cfa092444075de10f461345ac0536c1679a39244409e8bd01962345ac023ba675da39244405002f62c63345ac0c3d3d0aba6924440
  bbox:
  - -104.819115
  - 41.1449302
  - -104.8181694
  - 41.1457114
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000707 - Storey Gymnasium

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified). Rendered and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + Photos read/viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, no 429); Section 7 continuation read, photos viewed (SW front, NE rear + SE side, NE rear + NW side). Tall two-story red brick gym (1950), overall 180 ft E-W x 240 ft N-S, flat roof with low terra-cotta-capped brick parapet, regularly spaced multiple glass-block panels high in the walls, protruding horizontal brick bands; surrounded on three sides (not south) by one-story flat-roofed brick components with terra-cotta parapet/water table and darker brick below; main entrance centered west with enclosed entry, three sets of twin-leaf steel doors with transoms, canted flanking walls, flat canopy; ground four-light steel windows; north one-story component with concrete-capped brick pilasters and glass-block bays, three pedestrian doors; south side small two-light windows above first floor and brick-filled indentations; east/rear tall rectangular brick chimney, taller central stage component, twin-leaf/pedestrian doors, overhead garage door in the north component.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[05000707] top candidate as in front matter -- identity firm by name, point-in-footprint and plan. footprintProblem: `none` (checked). Anchor is the footprint ring vertex-mean, unverified. Frame u NE / v NW (ANG 26, rotated Cheyenne grid): front v-min (SW), rear/stage v-max (NE), north component u-min, south side u-max.

## Stages

1 Massing: one-story perimeter components on the simplified outline, tall gym block inset, taller rear stage block, rear chimney. 2 Openings/features: glass-block panels high on front/south/north gym walls and stage rear; south two-light row; front enclosed entry with three door sets and canopy, four-light ground windows; north pilasters/glass-block bays/doors; rear doors and garage door. 3 Materials: terra-cotta parapet caps, horizontal brick bands, water-table and darker base bands. Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW front; NE rear view also rendered and checked): glass-block row, banded brick gym over one-story perimeter and stage/chimney read against the photos.

## Palette / heights

Red brick walls (brick texture), dark built-up flat roofs, pale glass-block accent, pale terra-cotta trim. Gym eave 11.2 m and stage 13.0 m estimated from photos (footprint height 4.82 m matches only the one-story components); chimney 17.0 m.

## Gaps / unmodelled complex members

Single-building listing. Canted entry walls simplified to a rectangular enclosed entry; interior (bleachers, mezzanine, foyer) not modelled. No Mapillary needed; NPS photos sufficient.

## Stage-5 fix (2026-12-31, judge mean 3.3)

West front rebuilt centred and legible in this frame (west = u-min/SW long face): enclosed entry projection with canted flanking walls, three twin-leaf door sets with transoms, flat canopy attached over them with pale fascia; the stage-2 south-face canopy is roofed over dark so nothing floats. Continuous rhythmic glass-block band high in the west/south/north gym walls and rear stage face with mullion divisions, ground-floor four-light rhythm flanking the entry, south two-light row, north pilaster/glass-block bays with concrete caps, strengthened protruding bands, terra-cotta parapet caps, darker water-table base, brighter red brick. `candidate.gltf` = `rounds/stage-5.gltf` (sha256-verified, rerun-verified); rounds/stage-1..3 preserved as judged. Rendered vs the SW-front and NE-rear/NW photos. Pending re-judge, publishable false.

## Judge reviews

# Judge review — 05000707 Storey Gymnasium

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 2811 House Ave., Cheyenne, Laramie County, Wyoming.
  GERS `8ec4c009-8262-42bb-9235-14f0cf6ebb42` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000707.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000707.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000707
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `98a7338c2e216ab48cbbb701d9a7c4a76a11ed6f9d64d619206f5c6a4f8d474a`).
- footprintProblem: `none` — named 'Storey Gym' footprint, point-in-
  footprint, outline tracks the documented 180×240 ft plan.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: it ships with quality noted.

## Reasoning

Tall flat-roofed gym block inset behind one-story perimeter components,
taller rear stage block and rear chimney are present and recognisable
against the SW-front / NE-rear photos, and the high glass-block row and
horizontal brick bands are attempted. But the brick reads as one dark
uniform mass, the glass-block panels are small isolated windows rather
than the regularly spaced multiple-panel band high in the walls, and
ground-floor four-light windows are sparse/invisible on the front.

**Largest discrepancy:** the west front — Section 7 and the SW-front
photo show a centred enclosed entry with three sets of twin-leaf doors,
canted flanking walls and a flat canopy, fronting the long banded
facade. In the render the front is dominated by a blank one-story wall,
the entry doors barely read, and the canopy appears as a pale slab
floating detached at the side, so the building's principal face does
not identify it.

**Stage-5 fixes:** rebuild the west entry centred and legible — enclosed
projection, three door sets with transoms, canted flanks, canopy
attached at correct height/colour; enlarge/regularise the high
glass-block panels into a continuous rhythmic band on front/south/north;
add the ground-floor four-light window rhythm and north pilaster/
glass-block bays visibly; lighten/variegate the red brick, strengthen
protruding bands, terra-cotta parapet caps and darker water-table base.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Candidate verified byte-identical to `rounds/stage-5.gltf` (sha256
`f65ed971f5d5d8dc3a51980de4cafb7ff8b0e01120678c14198412a1117fd3d9`).
Render re-compared with Section 7 and the cached SW-front / NE-rear photos;
no geometry changed by this judge.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.5** |

Verdict: **PASS / publishable** — meets mean ≥ 3.5, no category < 3,
footprint fit ≥ 3 (up from stage-3 mean 3.3). The centred enclosed entry
with three door sets and attached canopy now reads on the principal face,
the high glass-block band and ground-floor rhythm are legible, and the
tall gym block, one-story perimeter, rear stage and chimney match the
photos on the correct footprint.

**Largest regression / remaining discrepancy:** the stage-5 glass-block
band over-regularises Section 7's "regularly-spaced, multiple-glass block
panels" into one continuous pale ribbon-glazing strip, and the brick
still reads as a single uniform brown-red mass with weak protruding
bands and terra-cotta caps; the canted entry flanks are barely legible.
Noted for any later round; not a bar to shipping at this score.
