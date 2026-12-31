---
nrhp_ref: '73001934'
name: Union Pacific Railroad Depot
state: wyoming
county: Laramie
city: Cheyenne
address: 121 W. 15th St.
gers_id: 66448b10-fca9-4766-bacd-42e302a2bed5
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: top candidate 66448b10-fca9-4766-bacd-42e302a2bed5 v3 named 'Cheyenne
  Depot Museum' (OpenStreetMap+Microsoft ML Buildings, point-in-footprint, polygon-overlap
  1.00, score 120.0, 1989.4 m2, height 6.84 m, 2 floors) -- identity firm by name/overlap/plan;
  outline ~108 m long x ~18.9 m wide vs documented 350x53 ft (106.7x16.2 m), absorbing
  cross-gable/dispatcher's-bay projections and platform edge, so the model is built
  to documented dimensions inset in the outline
lon: -104.8144926
lat: 41.1317676
eave_height_m: 11.0
total_height_m: 36.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001934
sculpt: sculpt.py
anchor:
  lon: -104.8144926
  lat: 41.1317676
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 01030000000100000006000000696e2af727345ac0ab9509bfd49044401f45420015345ac0c2d4e0c7e2904440b315ea9f16345ac05a1135d1e79044408171153026345ac01e38c2fddb904440bb4f447529345ac008baac78d9904440696e2af727345ac0ab9509bfd4904440
  bbox:
  - -104.8150304
  - 41.1314925
  - -104.8137818
  - 41.1320745
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001934 - Union Pacific Railroad Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 read, photos viewed (north facade from the plaza, several views). 1886-87 Richardsonian Romanesque depot by Van Brunt & Howe: immense three-storey centre block (122 ft) dominated by a six-storey clock tower (118 ft, ~22 ft square, offset at the west end of the centre block, steeply pitched pyramidal roof with flared eaves, weathervane, four clock faces flanked by engaged terra-cotta columns, terra-cotta turrets and round-arch arcade), single-storey west wing (98 ft) and 1922 east wing (130 ft), overall 350 ft x 53 ft; grey coursed quarry-faced ashlar sandstone with red sandstone/terra-cotta beltcourses, voussoirs, quoins, watertables and trim; round-arch street-level openings with paired sash, plain-lintel upper windows; steep side-gabled centre roof with two cross-gabled sections each side and four small hipped dormers north (dispatcher's bay with shed dormer south), moderately pitched hipped wing roofs with shed dormers, slate-tile roofing, stepped east-end parapet with the building's only chimney.

## Match decision / footprintProblem evidence

See front matter. Identity is firm; the outline is simply wider than the documented building. footprintProblem: `too-big` (single value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: documented-length wings/centre inset in the outline, hipped wing roofs, steep centre gable with cross gables both facades, square tower with turrets, arcade stage and pyramidal roof, east chimney. 2 Openings/features: round-arch wing arcades north and south, centre ground arches and upper paired windows, cross-gable windows, tower entry arch (enclosed breezeway), paired tower windows, four clock discs, arcade arches, centre-north hipped dormers, wing shed dormers, south dispatcher's bay. 3 Materials: buff/grey ashlar texture carries the colour, red-stone beltcourses/watertable and tower stage bands, pale cornice/copings. Render (NNE, north facade, matching the plaza photos) viewed: long low wings, cross-gabled centre and offset clock tower read against the photos; tower is west of centre as documented.

## Palette / heights

Buff/grey sandstone walls (ashlar texture), grey slate roofs, red-brown stone/terra-cotta accent bands, dark sash. Documented: 350x53 ft plan, tower 118 ft = 36.0 m total; centre eave 11.0 m, ridge 15.6 m, wing eave 6.2 m estimated from photos.

## Gaps / unmodelled complex members

Single-building listing (roundhouse/steam shop south of the tracks are separate structures, not modelled). South facade modelled to the Section 7 description (photos cover the north); clock-face numerals and terra-cotta ornament abstracted. No Mapillary needed.

## Stage 5 fix (judge HELD 2.8, features 2.5, too-big)

Script now builds only the stage-5 candidate; judged
`rounds/stage-1..3.gltf` preserved byte-for-byte, JUDGE/index untouched,
FOOTPRINTS/anchor unchanged:

- **Roof pitch raised**: wing hips ridge 9.2 -> 10.5 m, centre gable
  15.6 -> 17.3 m; cross gables deepened (projection to v +/-8.6,
  ridge 16.9 m) with red-stone parapet copings and finials; dormers
  raised to sit on the steeper slopes.
- **Tower slimmed/steepened**: shaft 6.7 -> 6.0 m square, pyramidal
  roof lengthened/steepened to the documented 36 m, clock faces
  enlarged to 3.0 m on all four sides, turrets enlarged, arcade arches
  enlarged and carried on all four faces below the roof.
- **Red-stone trim strengthened**: thicker beltcourses/watertable,
  alternating corner quoins at centre/wing ends, voussoir strips over
  every wing arcade arch north and south.
- **Inset verified**: outline in local uv is u -47.0..61.2,
  v -11.7..9.1; the model spans u -45..59, v -9..7 -- about 2 m inset
  at each end/side, with cross gables (v 8.6) and the dispatcher's bay
  (v -11) filling exactly the projections the oversize outline
  absorbed. Anchor remains the outline ring vertex-mean, unverified.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`a7f8e4ce94dcbd803d4ce67c4a5bf219b0553b927f5efe72d9b66ed372826397`,
6,750 triangles); rerunning `sculpt.py` clean reproduces it.
`render.png` (north facade, render_fit az -65 el 14) viewed against the
plaza photos: pitched wing/centre roofs, deep cross gables, slender
clock tower with legible clock/arcade and red beltcourses read as
photographed. Status remains held pending independent re-judge.

## Judge reviews

# Judge review — 73001934 Union Pacific Railroad Depot

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos (north facade
from the plaza, several views) in the shared Wyoming NPS cache (cache
only; no new NPS fetch, no Overpass).

- Identity: 121 W. 15th St., Cheyenne, Laramie County, Wyoming.
  GERS `66448b10-fca9-4766-bacd-42e302a2bed5` v3, named
  'Cheyenne Depot Museum', point-in-footprint, polygon-overlap 1.00,
  in `sculpt.py` FOOTPRINTS and README.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001934.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001934.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/73001934
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `c9ba8648bfb89ba1723dd1876af11bfd30acc2ad594668f06b6f4bff2bdb8ec1`).
- footprintProblem: `too-big` — identity is firm by name/overlap/plan,
  but the outline is ~108×18.9 m against the documented 350×53 ft
  (106.7×16.2 m), absorbing cross-gable/dispatcher's-bay projections and
  platform edge. The model is built to documented dimensions inset in the
  outline, so it does not fill its footprint and its placement rests on
  the oversize ring's vertex-mean (anchor unverified).

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.8** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3;
mean, features and footprint fit are below the bar. Ship-everything
applies: it ships with these scores, verdict and `too-big` noted, and
iteration continues.

## Reasoning

The documented composition is present: long single-storey wings (west
98 ft, 1922 east 130 ft), three-storey centre (122 ft), offset clock
tower at the west end of the centre, round-arch street-level openings,
cross gables, dormers, east chimney, buff/grey ashlar with red trim bands.
Wing/centre lengths in code (28/37/39 m) match the documented plan.

**Largest discrepancy:** silhouette detail — in the render the wing and
centre roofs read almost flat and the tower is squat, where the photos
show moderately pitched hipped wing roofs, a steep centre gable with
strong cross gables, and a slender six-storey tower whose steeply pitched
pyramidal roof, turrets, arcade and clock stage dominate. Cross gables
are shallow appliqué, turrets/arcade/clock barely read, and the red
sandstone/terra-cotta beltcourses, voussoirs and quoins that define the
facades are nearly absent beyond thin bands. The inset-in-oversize-outline
fit compounds this on the map.

**Stage-5 fixes:** raise wing-hip and centre-gable pitch and deepen cross
gables with terra-cotta parapet copings; slim the tower shaft, steepen
and lengthen its pyramidal roof, enlarge clock faces and make turrets/
arcade legible; strengthen red-stone beltcourses/voussoirs/quoins and
arch depth; document/verify the inset offset against the outline edges
(anchor check); then independent re-judge.

## Independent stage-5 re-judge (2026-12-31)

Not the sculptor; did not sculpt/fix. Render compared against nomination
Section 7/photos in the shared Wyoming NPS cache. Candidate verified
byte-identical to `rounds/stage-5.gltf` (sha256
`a7f8e4ce94dcbd803d4ce67c4a5bf219b0553b927f5efe72d9b66ed372826397`).
footprintProblem `too-big` stands: model built to documented 350x53 ft
inset ~2 m in the oversize outline, anchor unverified.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.9** |

Verdict: **HELD** (bar mean >= 3.5, no category < 3, footprint fit >= 3;
mean and footprint fit below bar). Ship-everything with
scores/verdict/`too-big` noted.

**Largest discrepancy / regression check:** no regression vs stage 3
(pitch/tower/trim all improved in code), but silhouette still falls
short of the plaza photos -- wing roofs read almost flat slabs, centre
cross gables are small, the tower's pyramidal roof is still squat
rather than a slender steep spire dominating the composition, clock/
arcade/turrets barely read, wing arches are narrow dark slits rather
than a round-arch arcade, and red beltcourses/quoins remain thin.
Next round: raise wing-hip pitch visibly, steepen/lengthen tower roof,
enlarge clock/arcade/arch openings, then re-judge.
