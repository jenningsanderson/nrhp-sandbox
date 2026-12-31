---
nrhp_ref: '100001052'
name: United States Post Office and Court House
state: wyoming
county: Laramie
city: Cheyenne
address: 2120 Capitol Ave.
gers_id: 0a587476-e10f-4606-b1d6-4aed35c9ef9c
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate 0a587476 v3 named 'Joseph C. O`Mahoney Federal Center'
  (OSM+Microsoft ML Buildings, 3917.0 m2, height 12.99 m, score 120.0, point-in-footprint,
  polygon-overlap 1.00); L outline = two-story main block + tower with SE entry projection,
  matching the documented approx 182x280 ft main block
lon: -104.8189649
lat: 41.1375086
eave_height_m: 30.0
total_height_m: 32.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001052
sculpt: sculpt.py
anchor:
  lon: -104.8189649
  lat: 41.1375086
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 0103000000010000000a000000492bbea170345ac09cc827bfa09144401329cde671345ac002c2e2cb9f9144409f6c6f5c6b345ac024809bc58b914440587b8e7e6a345ac013d962128991444056c2c9ec62345ac0c36bf2ef8e914440e9a3422b66345ac0acf01deb9891444077df8cf568345ac007efab72a1914440bad7eec366345ac00c1c7519a3914440a74fbc1468345ac0a5164a26a7914440492bbea170345ac09cc827bfa0914440
  bbox:
  - -104.819452
  - 41.1369956
  - -104.8185379
  - 41.1379135
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001052 - United States Post Office and Court House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified). Rendered and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + embedded photos read/viewed)

Text fetched to shared Wyoming NPS cache 2026-12-31 (paced, no 429; Photos PDF is a 1-page placeholder, exterior Photos 1-7 are embedded in the Text PDF and were viewed: east/front + tower south face, plaza, north, NW corner, west, SW corner, south). New Formalism, completed 1965: L composition of a two-story main block (approx 182x280 ft) and an eight-story office tower at its north end, approx 40x50 ft entry projection at the tower's southeast corner, east front plaza (site, not modelled). Flat roofs, red granite base, lighter red precast panels first story, tan concrete-tile solar screen spanning the main-block second story on all elevations with vertical windows behind, aluminium/glass entry vestibules east and in the L angle, narrow recessed first-story windows; tower differentiated with flat tan precast panel east/west faces and two recessed vertical window strips, egg-crate protruding frames with recessed windows in clusters on north/south faces, panel cap row; penthouses on main block and tower, tower chimney and antenna.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[100001052] top candidate as in front matter -- identity firm by current name, point-in-footprint, full polygon overlap and L plan. footprintProblem: `none` (checked). Anchor is the footprint ring vertex-mean, unverified. Frame u NE / v NW (ANG 26): east/front u-max, tower v-max (north), main block v-min (south).

## Stages

1 Massing: two-story main block, eight-story tower (L footprint with SE entry bay), flat roofs, both penthouses, tower chimney. 2 Openings/features: tan solar-screen band wrapping the main-block second story with windows behind, narrow first-story windows, east and L-angle glass vestibules, tower tan panel cladding, egg-crate window rows north/south/plaza faces, recessed vertical window strips east/west. 3 Materials: red granite base band, solar-screen grid strips on the east face, tower panel grid lines and cap row, antenna. Rendered with `pipeline/manual/render_fit.py` (`render.png`, east/front looking NW matching Photo 1; west view also rendered and checked): horizontal screened main block against the vertical egg-crate/panel tower reads against the photos.

## Palette / heights

Red granite/precast walls (ashlar texture), tan solar screen and tower panels (trim), dark flat roofs, blue-grey glazing accent. Main block 9.6 m; tower 30.0 m estimated from the documented panel rows (9 ft + 12 ft 8 in rows over stories 2-8) above the first story -- footprint height 12.99 m understates the tower; penthouses to 32.5 m, antenna excluded from total.

## Gaps / unmodelled complex members

Single-building listing; plaza/planters/flagpole are site features, not modelled. Solar-screen diamond tile pattern abstracted as a gridded tan band; signage lettering and Great Seal not modelled. No Mapillary needed; NPS photos sufficient.

## Stage-5 fix (2026-12-31, judge mean 3.2)

Surface system rebuilt: deep brown perforated solar screen over the full second story on every main-block elevation with pale tile grid and windows only as narrow dark slits; first story lighter red precast over a deep red granite base with narrow window rhythm; tower east/west clad in tan precast panels with panel grid and two recessed vertical window strips per face; egg-crate framed window clusters spread across the full tower north and south faces in regular rows; east and L-angle glazed entry vestibules with canopy slabs re-checked against Photo 1. `candidate.gltf` = `rounds/stage-5.gltf` (sha256-verified, rerun-verified); rounds/stage-1..3 preserved as judged. Rendered vs Photos 1/3/5/7 (east front, north, west, south). Pending re-judge, publishable false.

## Judge reviews

# Judge review — 100001052 United States Post Office and Court House

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and embedded Photos 1–7 in the shared
Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 2120 Capitol Ave., Cheyenne, Laramie County, Wyoming.
  GERS `0a587476-e10f-4606-b1d6-4aed35c9ef9c` v3.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001052.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001052.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/100001052
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `b01358d5cf0fe4497ce9808dd7592144a8fdeaaaa8487f23334190a529636372`).
- footprintProblem: `none` — named federal-center footprint, point-in-
  footprint, full polygon overlap, L plan = main block + tower + SE entry
  projection.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: it ships with quality noted.

## Reasoning

The L composition is right: horizontal two-story main block against the
eight-story tower at its north end, flat roofs, penthouses and entry
projection, on the correct footprint. Narrow first-story windows and
glass vestibules are present. What fails is the surface system that
makes this building identifiable in Photos 1 and 3–7.

**Largest discrepancy:** the tan concrete-tile solar screen, which
Section 7 says 'visually dominat[es]' the main-block second story on
all elevations, renders as a thin pale strip with dark windows punched
through it — inverted against the photos' deep brown perforated screen
with windows only faintly behind. Likewise the tower's tan precast
panel east/west faces render as huge blank red-brown walls, and the
egg-crate window clusters on the north/south faces shrink to one narrow
strip, so the tower reads as a plain slab.

**Stage-5 fixes:** make the solar screen a deep, darker tan/brown
perforated band occupying the full second story on every main-block
elevation, windows recessed/faint behind it, with a visible tile grid;
clad tower east/west in tan panels with the two recessed vertical
window strips; spread egg-crate framed window clusters across the full
tower north/south faces in regular rows; keep red granite base /
lighter red first-story precast distinct; re-check entry vestibules
against Photo 1.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Candidate verified byte-identical to `rounds/stage-5.gltf` (sha256
`deb17b57f4dfbecaef1f8ed0f3848bb28d7583f0a8a316e5bf7cb2cb1233ea44`).
Render re-compared with Section 7 and cached Photos 1–7; no geometry
changed by this judge.

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.4** |

Verdict: **HELD** — below the mean ≥ 3.5 bar (up from stage-3 mean 3.2;
ship-everything applies with quality noted). The deep brown gridded solar
screen now occupies the main-block second story and the tower is tan
panel-clad, so the surface system is much closer to Photos 1/5/7.

**Largest regression / remaining discrepancy:** the tower's two recessed
vertical window strips per panel face have become oversized solid black
bars dominating both visible tower faces, while the egg-crate framed
window clusters that define the tower's south face in Photo 1 are not
legible in the render — the tower still does not read as the documented
panel/egg-crate system. Secondary: screen window slits are stark black
punches rather than faint windows behind perforated tile, vestibules are
boxy pale slabs, and tower tan reads grey. Next round: narrow/recess the
strips, make egg-crate clusters legible on north/south faces, soften
screen slits.
