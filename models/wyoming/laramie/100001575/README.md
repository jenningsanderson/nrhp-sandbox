---
nrhp_ref: '100001575'
name: Mt. Sinai Synagogue
state: wyoming
county: Laramie
city: Cheyenne
address: 2610 Pioneer Ave.
gers_id: 848c2623-b93f-4da3-940a-dd787c5b0a97
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate 848c2623 v3 named 'Mt. Sinai Synagogue' (OSM+Microsoft
  ML Buildings, 1290.2 m2, height 5.35 m, score 115.0, point-in-footprint, name-sim
  1.00); near-square outline matches the documented approx 13,000 sq ft square plan
  with stepped east facade
lon: -104.8238432
lat: 41.1409193
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001575
sculpt: sculpt.py
anchor:
  lon: -104.8238432
  lat: 41.1409193
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 01030000000100000007000000b95d1e21b9345ac0d45d7e4c10924440eb41f79bbf345ac07d10b8640b9244409a38036dbc345ac07cd3f4d9019244403d8dc580b6345ac068565b560692444007d0effbb7345ac09b9f2cc60a9244406737e96cb7345ac09b2963320b924440b95d1e21b9345ac0d45d7e4c10924440
  bbox:
  - -104.8241949
  - 41.1406815
  - -104.8236391
  - 41.1411224
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001575 - Mt. Sinai Synagogue

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified). Rendered and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + embedded photos read/viewed)

Text fetched to shared Wyoming NPS cache 2026-12-31 (paced, no 429; Photos PDF is a 1-page placeholder, exterior photos are embedded in the Text PDF and were viewed: east facade/entry, east+south, SE corner, south elevation, NW corner/north). Mid-Century Modern, 1950, approx 13,000 sq ft, mostly one story with the two-story main sanctuary on the south portion; extruded red brick running bond on a stone water-table base, flat roofs at varying heights with native copper cornice, no overhang, large undecorated walls; east facade one-story lobby with lower flat roof extending over three sets of large wooden doors, granite inscription panels flanking, Star of David in brick/red granite centered on the sanctuary above the doors, ribbon stained glass at the top of the northern east wall; south elevation tall sanctuary wall with full-height stained glass at both ends, ribbon stained glass under the roofline, emergency door; west elevation plain brick with kitchen casement windows/door in the one-story NW portion and a tall brick chimney at the NW corner; north elevation one story, nine bays, full-height stained glass at the east end, sanctuary ribbon above; brick planter along facade/south.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[100001575] top candidate as in front matter -- identity firm by exact name, point-in-footprint and square plan. footprintProblem: `none` (checked). Anchor is the footprint ring vertex-mean, unverified. Frame u NE / v NW (ANG 26): east facade u-max, sanctuary v-min (south half), north elevation v-max, chimney NW.

## Stages

1 Massing: one-story square-plan block on the outline, two-story sanctuary mass over the south half, NW chimney. 2 Openings/features: three wooden door sets under the extended lobby roof, inscription panels, Star of David above, ribbon stained glass east-north/south-top/sanctuary-north, full-height stained glass at south ends and north-east end, north nine-bay windows/doors, west kitchen windows/door. 3 Materials: stone water table, copper cornice bands, brick planter. Rendered with `pipeline/manual/render_fit.py` (`render.png`, east+south; NW/north view also rendered and checked): tall blank sanctuary brick, ribbon/full-height glass, wooden doors under the low roof and chimney read against the photos.

## Palette / heights

Extruded red brick (brick texture), dark bronze-brown flat roofs/wooden doors, blue stained-glass accent, pale stone/copper trim. One-story block 4.2 m, sanctuary 8.5 m estimated from photos (footprint height 5.35 m sits between the two masses), chimney 10.5 m.

## Gaps / unmodelled complex members

Single-building listing; detached garden shed and fences not modelled. Stained-glass imagery (menorah, tribes, holidays) abstracted as plain glazing; inscription lettering abstracted as panels. No Mapillary needed; NPS photos sufficient.

## Stage-5 fix (2026-12-31, judge mean 3.3)

East facade signature elements at photo proportion: three large golden/tan wooden door sets full-height under a clearly extended dark lobby roof, with panel divisions and small windows; inscription panels with lettering ticks flanking under the roofline; Star of David drawn as an actual six-pointed star (two opposed triangle outlines, pale stone, granite centre disc) centred above the doors; ribbon and full-height stained glass strengthened as continuous divided glazing; north nine-bay rhythm and west kitchen windows enlarged; stone water table and dark copper cornice on both roof levels; brighter extruded red brick, dark flat roofs. `candidate.gltf` = `rounds/stage-5.gltf` (sha256-verified, rerun-verified); rounds/stage-1..3 preserved as judged. Rendered vs east/south and NW/north photos. Pending re-judge, publishable false.

## Judge reviews

# Judge review — 100001575 Mt. Sinai Synagogue

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and embedded exterior photos in the shared
Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 2610 Pioneer Ave., Cheyenne, Laramie County, Wyoming.
  GERS `848c2623-b93f-4da3-940a-dd787c5b0a97` v3.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001575.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001575.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/100001575
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `f2e0372a63efcc2dfdca9ffc811d228283d895507ad418bd8c8d4193c8fa3557`).
- footprintProblem: `none` — exact-name footprint, point-in-footprint,
  near-square outline matching the documented ~13,000 sq ft square plan.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: it ships with quality noted.

## Reasoning

One-story square block with the two-story sanctuary mass over the south
portion, NW chimney, ribbon stained glass under the roofline and
full-height stained glass at the south ends all read against the
east/south photos, on the correct footprint. The east facade, however,
loses its signature elements at render scale.

**Largest discrepancy:** the three sets of large wooden doors — in the
photos the dominant golden/tan feature of the east facade, full-height
under the extended lobby roof and flanked by inscription panels —
render small, dark brown and recessed, nearly invisible; the Star of
David above them renders as a scatter of pale dots, not a star. Brick
is uniformly too dark against the photos' brighter extruded red brick,
and the flat roofs read brown rather than dark with a copper cornice.

**Stage-5 fixes:** enlarge the three door sets to photo proportion and
colour them golden wood with panel divisions, under a clearly extended
lobby roof; make inscription panels flanking them legible; draw the
Star of David as an actual six-pointed star in pale stone/granite
centred above the doors; brighten/variegate the red brick, darken roofs,
strengthen stone water table and copper cornice; verify north nine-bay
rhythm and west kitchen windows in a second render.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Candidate verified byte-identical to `rounds/stage-5.gltf` (sha256
`e0c390b78b752a430d37aa349f1b09fd29407a6968d8e14e2a7589f84d347c6d`).
Render re-compared with Section 7 and the cached exterior photos; no
geometry changed by this judge.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.2** |

Verdict: **HELD** — below the mean ≥ 3.5 / no-category-<3 bar (stage-3
mean 3.3; ship-everything applies with quality noted). Massing, ribbon
and full-height stained glass, and the square footprint remain right.

**Largest regression / remaining discrepancy:** the east-facade signature
still fails in the render despite the stage-5 claim — the three large
wooden door sets render as a grey/tan panel grid with dark slots, not
the dominant golden wood doors of the photos, the inscription panels are
invisible, and the Star of David, though now a real six-pointed star, is
grossly oversized and pale against Section 7's small brick/red-granite
star centred above the doors. Brick remains muted brown against the
photos' bright extruded red brick, roofs read as black slabs, and the
lobby roof over-extends as a thin floating plane. Next round: golden
full-height doors at photo proportion, shrink/recolour the star to
brick/granite, brighten brick, legible inscription panels.
