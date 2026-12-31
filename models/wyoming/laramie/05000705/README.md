---
nrhp_ref: '05000705'
name: Hebard Public School
state: wyoming
county: Laramie
city: Cheyenne
address: 413 Seymour Ave.
gers_id: a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59 v2 unnamed
  (OSM+Microsoft ML Buildings, 2970.7 m2, height 5.56 m, score 38.1, 1.9 m from NRHP
  point, next candidate 270 m away); rotated outline 74.0x67.5 m vs documented overall
  250x222 ft (76.2x67.7 m) and its U-plan with open courtyard tracks the 1945 west
  bar plus 1948 north and 1951 south wings
lon: -104.8001863
lat: 41.1256686
eave_height_m: 5.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000705
sculpt: sculpt.py
anchor:
  lon: -104.8001863
  lat: 41.1256686
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000f00000038dca22740335ac08dfcb0941b904440060fd3be39335ac0208ab8ef0790444079ea910637335ac0aec89ef309904440cbcbab8438335ac0e13f82870e904440c87c40a033335ac0e5f04927129044400a86730d33335ac045d1a865109044405f4ebffa2e335ac026506969139044402ff2fcb330335ac059ada7b11890444036655d9239335ac0a934bd1f12904440823eece03b335ac0b86d293119904440208ebffe35335ac0f7c0d88c1d9044402004899235335ac0bc66a8401c90444075f74a6a32335ac0d9bb9a971e904440f7e6374c34335ac0ac9ad65c2490444038dca22740335ac08dfcb0941b904440
  bbox:
  - -104.8007907
  - 41.1252422
  - -104.7997424
  - 41.1261097
publishable: true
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

# 05000705 - Hebard Public School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential, no 429); Section 7 read, photos viewed. 1945 one-story common-bond red brick Modern school (222 ft E-W x 250 ft N-S overall), flat tar-and-gravel roof on steel joists, low concrete/terra-cotta-capped parapet, decorative geometric brick band above the lintels, narrow contrasting concrete sill band, regularly spaced concrete-capped brick pilasters, alternating brick segments and triple aluminium windows with light panels above on the west/north walls, recessed twin-leaf main entrance with multi-light transom, rail-lined walk and aluminium 'Hebard School' letters, secondary north/east entrances; 1948 north wing and 1951 south wing forming a U-plan open to the east, south wing with high windows and an arched-roof auditorium/gymnasium at its east end; two tall rectangular brick chimneys in the west component. Photos: SW main entrance/front, NW side, front+NW.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[05000705] top candidate a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59 v2 unnamed (OSM+Microsoft ML Buildings, 2970.7 m2, height 5.56 m, score 38.1, 1.9 m from NRHP point, next candidate 270 m away); rotated outline 74.0x67.5 m vs documented overall 250x222 ft (76.2x67.7 m) and its U-plan with open courtyard tracks the 1945 west bar plus 1948 north and 1951 south wings. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: west bar, north and south wings around an open courtyard, arched-roof auditorium block at the south wing's east end. 2 Openings/features: triple windows with light panels on SW/NW/courtyard walls, recessed main entrance with steps/rail, north and east entrances, high south-wing windows, auditorium east window, two chimneys. 3 Materials: parapet caps, decorative lintel band, sill and foundation bands, concrete-capped pilasters, entrance sign panel. Render (SW front, matching the main-entrance nomination photo) viewed: long low pilastered bar, triple-window rhythm, centred entrance, chimneys and U-plan wings read against the photos; brick texture carries the red-brick colour.

## Palette / heights

red brick walls (brick texture carries the colour), grey tar-and-gravel flat roofs, dark aluminium-framed glass, concrete trim. Heights: parapet 5.2 m, auditorium arch 7.1 m, chimneys 9.2 m, estimated from photos/footprint height 5.56 m.

## Gaps / unmodelled complex members

Single-building listing; 1948/1951 wings and auditorium modelled as part of the listed building. Name lettering abstracted to a panel; geometric brick pattern abstracted to a band; later handicapped-entrance hallway on the south wing not modelled (undated in nomination). No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge review — 05000705 Hebard Public School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 413 Seymour Ave., Cheyenne, Laramie County, Wyoming.
  GERS `a0bc7d4c-2aa9-4805-b7e7-0b9b8f09ee59` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000705.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000705.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000705
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `c256080d0d8bae064f6dd9b38bdab0bf272b0a1be1e5151f3b7882cdf93d1715`).
- footprintProblem: `none` — rotated outline 74.0×67.5 m against the
  documented overall 250×222 ft (76.2×67.7 m), and its U-plan with open
  courtyard tracks the 1945 west bar plus 1948 north and 1951 south
  wings; 1.9 m from the NRHP point with the next candidate 270 m away.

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
Ship-everything applies regardless: a below-bar model would still ship
with quality noted; this one clears the bar.

## Reasoning

The long low one-story west bar, U-plan wings around the open courtyard,
arched-roof auditorium at the south wing's east end, two tall brick
chimneys, concrete-capped pilaster rhythm, alternating brick segments
and triple windows, lintel/sill bands and centred recessed entrance
all read against the SW-front and NW-side photos, at the documented
overall extent. Bay regularity is preserved with no complexity added
without evidence.

**Largest discrepancy:** the triple aluminium windows merge into single
wide dark slots and the light-coloured panel documented above each
window is barely visible, so the west elevation reads plainer and
darker than the photos; the entrance likewise reads as a small dark
door rather than the recessed twin-leaf entry with multi-light transom
and aluminium name letters.

**Fixes for a later round (optional, not blocking):** divide each
triple window into three lights with a real light panel above; deepen
the entrance recess with twin leaves, transom and sign panel; sharpen
the geometric lintel band and pilaster caps; check the auditorium arch
profile against its east elevation.
