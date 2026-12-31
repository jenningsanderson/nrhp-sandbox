---
nrhp_ref: '79002611'
name: Castle on 19th Street
state: wyoming
county: Laramie
city: Cheyenne
address: 1318 E. 19th St.
gers_id: 2457556a-0068-4ef4-9e07-3c5695ebe039
gers_ids:
- 2457556a-0068-4ef4-9e07-3c5695ebe039
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 2457556a-0068-4ef4-9e07-3c5695ebe039 v2 named 'Castle
  on 19th Street' (OSM+Microsoft ML, dist 8.4 m, 178.7 m2, height 5.09 m, score 56.6);
  outline main cube approx 12x12 m plus south/west porte-cochere strip
lon: -104.8018041
lat: 41.1413536
eave_height_m: 7.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002611.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002611.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002611
sculpt: sculpt.py
anchor:
  lon: -104.8018041
  lat: 41.1413536
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000900000090076c184f335ac0d03f660c18924440cbee6e0a50335ac03fa7203f1b92444077b92d3652335ac01c61acca19924440ad5c5e6f51335ac0d630e829179244400c4bf21252335ac0ad2704bc169244400cd8c4b851335ac00dc0ab8a1592444031a072a74f335ac0fa4e82ed169244408ae8d7d64f335ac0717fe48c1792444090076c184f335ac0d03f660c18924440
  bbox:
  - -104.8018928
  - 41.1412824
  - -104.8017026
  - 41.1414565
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002611 - Castle on 19th Street

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5, sha256-verified (stage-5 note below)). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. 1914 Mission Style massive two-story wood-frame cube in coarse aggregate concrete, flat built-up roofs, parapets with curvilinear gables and modified Stars-of-David, SE-quarter tower with pyramidal Spanish-tile-look roof and exposed rafters, large south porte-cochere/veranda with semicircular arches on rectilinear pedestals and roof deck above, double-hung windows plus two large south plate windows, west atrium on brackets, north rear stair.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[79002611]: top candidate 2457556a-0068-4ef4-9e07-3c5695ebe039 v2 named 'Castle on 19th Street' (OSM+Microsoft ML, dist 8.4 m, 178.7 m2, height 5.09 m, score 56.6); outline main cube approx 12x12 m plus south/west porte-cochere strip. footprintProblem: `none`. Anchor is the footprint ring vertex-mean of all modelled footprints, unverified.

## Stages

1 Massing: concrete cube, SE tower + pyramid roof, porte-cochere slab/parapet/piers, west atrium. 2 Openings: three porte arches + west arch, plate/double-hung/tower windows, deck doors. 3 Materials: parapet bands, stepped curvilinear-gable parapets with star discs, vigas/rafter tails, impost mouldings. Stucco texture carries the aggregate-concrete colour.

## Palette / heights

Eave 7.0 m, total 12.4 m, estimated from nomination/photos (see sculpt.py NOTE); pending judge.

## Gaps / unmodelled complex members

Driveway/stair/landscaping not modelled; star medallions abstracted as discs; interior six apartments not modelled. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 HELD review (mean 3.10, footprintProblem
none), judged `rounds/stage-1..3.gltf` and `JUDGE.md` preserved
byte-for-byte; the script now builds only the stage-5 candidate.
FOOTPRINTS and anchor unchanged.

- Porte-cochere arches opened: filled arch panels removed, spandrel
  walls built above each semicircular arch curve between the
  rectilinear pedestals, with arch-ring trim and imposts, porte
  floor, low veranda wall in the two eastern bays and the western
  bay left as the open driveway; west arch opened likewise, so
  veranda depth/drive-through reads as in photos 2-4.
- Porte and deck parapets raised into legible curvilinear
  (Mission) gables with curved-shoulder profiles and actual
  six-point star medallions (modified Stars-of-David, not discs),
  centred as in photo 2; south/east/north deck parapet gables added.
- Two south plate windows made large and plate-like with mullions;
  tower windows shrunk and grouped as three small lights south and
  east; viga row under the porte parapet and rafter-tail rows under
  the tower eaves; west atrium brackets and north rear frame stair
  added.
- Aggregate concrete lightened; porte parapet/spandrels in pale
  fine-grained stucco-like trim differentiated from the cube.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`540fb3d197d72a657cf15630bf499e110a42d96bff21f9f7757ad9146d823577`,
3,988 triangles); clean rerun reproduces it. `render.png` (az 45,
south+east) viewed against photos 1-2, plus a south-west check
render: open arches, star gables, vigas and grouped tower lights
read as photographed. Status remains held pending independent
re-judge; front matter above is the stage-3 record for the
coordinator to update.

## Judge reviews

# JUDGE — 79002611 Castle on 19th Street (stage 3)

Independent judge (did not sculpt). Read SKILL.md/README, building README/render, nomination Section 7 and photos from Wyoming NPS cache. Candidate == stage-3 verified: sha256 `59fc896cbf6fbd971b8ce61ddd173955d946d4e7fb976cc82f4016722f6afd0f` for both `candidate.gltf` and `rounds/stage-3.gltf`.

## Identity / footprintProblem
Identity confirmed: 1914 Mission Style, massive two-story cube, SE-quarter tower, south porte-cochere/veranda — model has all three in correct relation. footprintProblem: `none` accepted — named candidate 2457556a-0068-4ef4-9e07-3c5695ebe039, 178.7 m2, main cube plus porte strip matches photos.

## Scores (0-5)
- Massing/roof: 3.5 — cube, flat roofs, SE tower with pyramidal tile-look roof correct; tower roof slightly plain/steep, exposed rafters not legible.
- Openings/bays: 2.5 — double-hung rhythm present, but porte arches render as solid black filled panels, not open semicircular arches; two large south plate windows not legible as such; tower windows too tall/regular vs grouped small lights in photo 1.
- Features: 2.5 — curvilinear-gable parapets reduced to small stepped blocks; modified Stars-of-David rendered as black discs (reads as round windows, wrong silhouette/detail); vigas/impost mouldings barely legible; west atrium/rear stair not evident in render.
- Materials/color: 3.0 — uniform brown aggregate-concrete plausible in B&W photos, red-brown tower roof plausible for Spanish-tile-look; walls read too dark/flat, porte fine-grained stucco not differentiated.
- Footprint fit: 4.0 — named footprint, cube+porte strip used; anchor unverified per README.

Mean: 3.10. Verdict: **HELD** — below pass bar (mean >=3.5, no category <3, footprint >=3); openings and features <3.

## Largest discrepancy
The porte-cochere: nomination/photos show three tall OPEN semicircular arches on rectilinear pedestals (driveway under western third, veranda under rest, roof deck above); model fills each arch with a solid dark panel, so the signature front reads as a closed arcade wall.

## Stage-5 fixes
1. Open the three south (and west) arches — remove filled arch panels, keep pedestals/imposts, show veranda depth/drive-through.
2. Raise porte and tower-deck parapets into legible curvilinear gables with actual star (not disc) medallions, centred as in photo 2.
3. Make two south plate windows large/plate-like; shrink/group tower windows; add viga/rafter-tail row under porte parapet and tower eaves.
4. Lighten/differentiate concrete vs stucco porte; re-render from photo 1/2 viewpoints.

---

## Independent stage-5 re-judge (2026-12-31)

Independent judge (session b69e1ac4-1bfc-48bb-a592-915f8a82cf28); did not sculpt or fix this model. Read repo SKILL.md/README, building README/JUDGE, nomination Section 7 and photos in the shared NPS cache, and viewed render.png against photos 1-2. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (sha256 540fb3d197d72a657cf15630bf499e110a42d96bff21f9f7757ad9146d823577). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Scores (0-5)
- Massing/roof: 3.5 — massive two-story cube, flat roofs, SE-quarter tower with pyramidal Spanish-tile-look roof, south porte-cochere/veranda in correct relation; tower roof still plain/steep.
- Openings/bays: 3.5 — porte arches now open (western driveway bay clear, eastern veranda bays with low wall and depth, no filled black panels), two large south plate windows legible, tower windows shrunk/grouped as small lights, double-hung rhythm regular; eastern arch curves still read small/squashed vs the tall semicircular arches in photo 2.
- Features: 3.5 — curvilinear-gable parapets legible with actual six-point star medallions (modified Stars-of-David, not discs), viga row under porte parapet and rafter tails under tower eaves, imposts/pedestals; viga row reads as a dotted trim line.
- Materials/color: 3.5 — lightened aggregate concrete cube differentiated from pale fine-grained stucco-like porte parapet/spandrels, red-brown tower roof plausible for tile-look metal in B&W photos.
- Footprint fit: 4.0 — named footprint 2457556a-0068-4ef4-9e07-3c5695ebe039, 178.7 m2, main cube plus porte strip matches photos. Anchor unverified.
- **Mean: 3.60**
- **Verdict: PASS** — mean >= 3.5, no category < 3, footprint >= 3, up from stage-3 3.10.
- **footprintProblem: none**

### Regression/detail pass
No regression: stars are stars not discs, windows stay regular with no irregular/overlapping openings, arches open rather than filled. Largest remaining discrepancy is arch proportion/height in the eastern porte bays and dotted viga legibility, neither below category bar.

### Optional further fixes
Raise eastern arch openings toward photo 2 proportions, deepen veranda shadow/depth, and make vigas project as round ends rather than dots.

Judge appended JUDGE.md only; sculpt.py/README/index untouched.
