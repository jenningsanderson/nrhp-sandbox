---
nrhp_ref: '05000706'
name: Johnson Public School
state: wyoming
county: Laramie
city: Cheyenne
address: 711 Warren Ave.
gers_id: 90995efa-528f-4c40-b7bd-1f1917b542d5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
footprint_evidence: top candidate 90995efa-528f-4c40-b7bd-1f1917b542d5 v2 named 'Laramie
  County School District 1' (OSM+Microsoft ML Buildings, 4711.0 m2, height 8.91 m,
  4 floors, score 90.0, point-in-footprint); rotated outline is a near-solid 66x74
  m rectangle vs documented overall approx. 280 ft N-S x 250 ft E-W (85x76 m), so
  the original bar, wings and gymnasium are rooted inside the outline at reduced extent
lon: -104.819913
lat: 41.1447824
eave_height_m: 11.4
total_height_m: 12.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000706
sculpt: sculpt.py
anchor:
  lon: -104.819913
  lat: 41.1447824
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000a0000004884ebf67e345ac0714bf5ae8b924440f454e2957f345ac0e80bc62d8b924440d84a43e87b345ac03ca583f57f92444062ecce247b345ac02ff7c951809244408683ceb579345ac0144ceb257c9244404aecdade6e345ac0ec3d4b468492444090d7834971345ac07df9ae528b92444065bcf78175345ac00656c49f97924440fa111a1c80345ac0631b02918f9244404884ebf67e345ac0714bf5ae8b924440
  bbox:
  - -104.8203192
  - 41.1444137
  - -104.819267
  - 41.1452522
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000706 - Johnson Public School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential, no 429); Section 7 read, photos viewed. 1923 2-1/2 story dark red brick Collegiate Gothic school, garden-level basement, T-plan original (185x60 ft north-south bar, 67x45 ft west component), flat tar-and-gravel roof, terra-cotta-capped parapet with balustrade-like indentations and incised 'Johnson School' signboard on a raised centre, terra-cotta cornice/watertable/lintels/sills/surrounds, full-height advanced quoin-accented entrance with 1923 date lintel and moulded terra-cotta trim (architrave panelled at nomination), triple double-hung window sets with transoms aligned on both stories, paired entrance windows; 1953-54 west gymnasium/auditorium with terra-cotta-capped pilasters, brick diapering, high glass-block panels and small first-story windows; 1955-56 lower north/south wings advancing slightly east of the facade with glass-block-plus-vent windows, quoins and end entrances; one-story north connector with overhead garage door. Record address 711 Warren Ave.; nomination text also gives 2810 House Ave. Photos: east front, SW rear, entrance detail, west rear+south side, front+south side.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[05000706] top candidate 90995efa-528f-4c40-b7bd-1f1917b542d5 v2 named 'Laramie County School District 1' (OSM+Microsoft ML Buildings, 4711.0 m2, height 8.91 m, 4 floors, score 90.0, point-in-footprint); rotated outline is a near-solid 66x74 m rectangle vs documented overall approx. 280 ft N-S x 250 ft E-W (85x76 m), so the original bar, wings and gymnasium are rooted inside the outline at reduced extent. footprintProblem: `too-small`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: east original bar with advanced entrance and raised sign parapet, lower north/south wings advancing east, tall west gymnasium block, intervening component, one-story north connector. 2 Openings/features: triple window sets both stories plus garden level, panelled entrance with steps and paired windows, wing glass-block/vent windows and end entrances, gymnasium high glass-block and small windows on west/south/north, garage door, chimney. 3 Materials: terra-cotta cornice/watertable/sill bands, parapet caps, entrance quoins/surround/date panel, balustrade indentations, gymnasium pilasters with diapered panels. Render (east front + south wing, matching the front+south nomination photo) viewed: triple-window facade, advanced entrance, lower advancing wings and tall gymnasium behind read against the photos; brick texture carries the dark-red-brick colour.

## Palette / heights

dark red brick walls (brick texture carries the colour), grey tar-and-gravel flat roofs, pale terra-cotta trim, glass-block/dark glass accent. Heights: original parapet 11.4 m, sign parapet 12.85 m, wings 8.8 m, gymnasium 11.0 m, estimated from photos/footprint height 8.91 m.

## Gaps / unmodelled complex members

Single-building listing; 1950s additions modelled as part of the listed building. Sign/date lettering abstracted to panels; brick diapering abstracted to pale panels between pilasters. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix (judge HELD 3.3, footprint fit 2.5, too-small)

Script now builds only the stage-5 candidate; judged
`rounds/stage-1..3.gltf` preserved byte-for-byte, JUDGE/index untouched,
FOOTPRINTS/anchor unchanged:

- **Stretched to documented extent**: composition now spans approx.
  85 m N-S (v -42.5..42.5) x 76 m E-W (u -33..43), the documented
  approx. 280x250 ft overall, accepting overshoot of the too-small
  66x74 m outline; east front kept on the outline's east edge, original
  bar/wings/gymnasium/intervening component/connector respaced to match.
- **Gymnasium articulated on all exposed sides**: pilasters with
  terra-cotta caps and diapered panels (with dark diamond centres) on
  west, south and north elevations, high glass-block + small first-story
  windows retained on all three, north-end entrance with flat awning added.
- **Sign parapet sharpened**: raised to 13.35 m with pale terra-cotta
  signboard panel and recessed lettering field (lettering abstracted);
  balustrade-like parapet indentations rebuilt as pale piers with dark
  recessed slots across the facade.
- **Entrance pale-panelled**: pale panelled door leaves in the moulded
  terra-cotta surround with quoins and date-lintel panel, per the
  entrance-detail photo.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`4287cfe6c70ac58206d0232d44fdee245b9512f27dd6866cab314a8ead58ebea`,
8,516 triangles); rerunning `sculpt.py` clean (candidate deleted first)
reproduces it. `render.png` (east front + south wing, render_fit az 5
el 14) viewed against the front+south nomination photo: stretched
wings, triple-window facade, raised sign parapet, pale entrance and
pilastered gymnasium behind read as photographed. Status remains held
pending independent re-judge; front-matter heights are stage-3 values
for the coordinator to update (sign parapet now 13.35 m).

## Judge reviews

# Judge review — 05000706 Johnson Public School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 711 Warren Ave. (nomination text also gives 2810 House Ave.),
  Cheyenne, Laramie County, Wyoming.
  GERS `90995efa-528f-4c40-b7bd-1f1917b542d5` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000706.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000706.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000706
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `e6e9d75da880406c8eb97d070365a51718f5786d9fd6a30db21d1b45540c15c4`).
- footprintProblem: `too-small` — named, point-in-footprint near-solid
  66×74 m rectangle against the documented overall approx. 280 ft N-S ×
  250 ft E-W (85×76 m), so the original bar, 1955-56 wings and
  gymnasium are rooted inside the outline at reduced extent.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: it ships with quality noted.

## Reasoning

Against the east-front and front+south photos the model is recognisable
and well composed: 2-1/2 story dark-red-brick original bar with triple
window sets aligned on both stories plus garden level, full-height
advanced entrance, terra-cotta cornice/watertable bands, lower
north/south wings advancing slightly east with glass-block/vent
windows and end entrances, and the tall west gymnasium behind. It is
held on footprint fit and mean, not on identity.

**Largest discrepancy:** the whole complex is compressed into the
too-small outline — roughly 74 m against the documented 85 m N-S
extent — so the original bar, wings and gymnasium crowd together and
the gymnasium's long pilastered, diapered, glass-block elevations read
as a largely blank dark block behind the facade; the raised
'Johnson School' sign parapet and balustrade indentations are also
barely legible, and the panelled entrance renders dark where the
photos show pale panelled doors in moulded terra-cotta trim.

**Stage-5 fixes:** stretch the composition toward the documented
85×76 m overall extent (accepting outline overshoot) or record why the
compressed extent must stand; articulate the gymnasium elevations with
pilasters, diapered panels and high glass-block on all sides; raise
and sharpen the sign parapet with its balustrade indentations; make
the entrance doors pale-panelled with visible quoins, date lintel and
terra-cotta surround.

## Independent stage-5 re-judge (2026-12-31)

Not the sculptor; did not sculpt/fix. Render compared against nomination
Section 7/photos in the shared Wyoming NPS cache. Candidate verified
byte-identical to `rounds/stage-5.gltf` (sha256
`4287cfe6c70ac58206d0232d44fdee245b9512f27dd6866cab314a8ead58ebea`).
footprintProblem `too-small` stands: composition now spans the documented
approx. 85x76 m overall extent, accepting overshoot of the 66x74 m outline;
anchor unverified.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.3** |

Verdict: **HELD** (bar mean >= 3.5, no category < 3, footprint fit >= 3;
mean below bar). Ship-everything with scores/verdict/`too-small` noted.

**Largest discrepancy / regression check:** no regression vs stage 3 --
stretching to documented extent and the raised sign parapet/pale entrance
help -- but in the render the gymnasium's long exposed elevation still
reads as a largely blank dark block (pilasters/diaper/glass-block barely
legible at map scale), the 'Johnson School' signboard/balustrade slots
remain near-illegible, and the entrance doors still render dark rather
than pale-panelled. Next round: articulate gymnasium long elevations and
sign/entrance contrast, then re-judge.
