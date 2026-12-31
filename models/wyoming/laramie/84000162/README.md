---
nrhp_ref: '84000162'
name: Masonic Temple
state: wyoming
county: Laramie
city: Cheyenne
address: 1820 Capitol Ave.
gers_id: 4b669ae2-bd0b-4697-b08c-88bbf14016ae
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate 4b669ae2-bd0b-4697-b08c-88bbf14016ae v1 named "Masonic
  Building" (OpenStreetMap, point-in-footprint, dist 0.0 m, 1302.3 m2, floors 3, score
  105.0, name-sim 0.60); outline 33.3x40.8 m with the southwest step tracks the modified
  U plan
lon: -104.8171725
lat: 41.1349634
eave_height_m: 13.2
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000162
sculpt: sculpt.py
anchor:
  lon: -104.8171725
  lat: 41.1349634
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000007000000d53f886448345ac08fcaa88d45914440df991ab24b345ac036bc6aaf4f914440300d688e51345ac02d4e6b894b91444049d16f044e345ac05cf7a0b140914440d9942bbc4b345ac097db076a42914440bb7b80ee4b345ac0d24fdd0143914440d53f886448345ac08fcaa88d45914440
  bbox:
  - -104.8174778
  - 41.1347868
  - -104.8169185
  - 41.1352443
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000162 - Masonic Temple

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheet read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 and its continuation sheet read, photos viewed (1984 east front and east+north facades; c.1901/1903 historic views and interiors not modelled as current state). Three-story buff-brick Second Renaissance Revival temple, basically rectangular with the 1929 stage addition on the west/southwest giving a modified U plan; north and east facades seen from the street. Main entrance on the slightly advanced east face: recessed double glass doors under a decorative raised semicircular brick arch with a large semi-elliptical stone feature inscribed 'Masonic Temple' in place of a fanlight (lettering abstracted); single door at the south end of the east facade. First-floor paired windows with jack arches, some glass block; molded brick watertable. Second story: adjacent raised semicircular brick arches with voussoirs enclosing recessed coupled round-head windows with an oculus between arch and windows, some stained glass; smaller coupled windows over the entry; single round-head windows flanking the south-end pairs; four painted Masonic symbols on the north facade (abstracted as discs); molded brick belt course. Third story paired 1-over-1 double-hung windows grouped by a brick label with pilaster-like mullion, brick corbelling mirroring the second-story arches; dentil/modillion cornice removed mid-century, not modelled. Post-1903-fire moderately pitched hipped roof, main east-west hip intersected by a north-south hip ending at a west parapet; asphalt shingles since 1980.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[84000162]: top candidate 4b669ae2-bd0b-4697-b08c-88bbf14016ae v1 named 'Masonic Building' (OpenStreetMap, point-in-footprint, dist 0.0 m, 1302.3 m2, floors 3, score 105.0, name-sim 0.60); outline 33.3x40.8 m with the southwest step tracks the modified U plan. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main block plus southwest addition step, slightly advanced entry bay, intersecting moderately pitched hips, west parapet. 2 Openings/features: east (6 bays + entry) and north (5 bays) temple bays -- paired first floor, coupled round-head second floor with oculus under raised arch surrounds, paired third floor -- entry arch with inscribed stone panel and steps, smaller coupled windows over entry, south-end door and flanking singles, north symbol discs, plainer south/west paired windows. 3 Materials: watertable, belt course, corbelled cornice with brackets, brick labels over third-story pairs. Render (NE, east front + north facade, matching the 1984 nomination photo) viewed and compared: arch/oculus rhythm, entry and hip roof read against the photo.

## Palette / heights

Buff brick walls (brick texture), dark asphalt hip roof, stained-glass-toned glazing, pale stone/brick trim. Heights estimated from photos (Overture floors=3, no height): eave 13.2 m, hip top 17.6 m.

## Gaps / unmodelled complex members

Single-building listing; the 1929 addition is inside the matched footprint and modelled as the southwest step (its red-brick inner walls are not exterior). Inscription lettering and painted symbols abstracted (panel/discs, no lettering); voussoir/jack-arch detail simplified; south/west fenestration inferred regular. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.2; largest discrepancy
color/materials), `sculpt.py` edited by hand only — embedded
`FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county index
untouched, judged `rounds/stage-1..3.gltf` preserved byte-for-byte (the
script now builds only the stage-5 candidate):

- **True buff brick**: wall lightened to [0.87,0.74,0.56]; arch
  surrounds, watertable, belt course and cornice bands are now
  brick-toned (wall) with only the thin arch outline in pale trim —
  voussoir read, not pale stone.
- **Clean coupled bays**: second-story sashes narrowed (0.92 m,
  5.15–8.55 m) and set 0.14 m proud of the arch-surround plane (the
  coplanar arch fans were the diagonal-blob artifact), oculus reduced
  to 0.62 m and clear of the sashes; bay rhythm otherwise unchanged.
- **Hips/cornice**: main hip raised to 19.4 m with the intersecting
  north–south hip at 18.9 m and a capped west parapet; cornice rebuilt
  as two stepped corbel-table bands with protruding brick corbel
  blocks at 1.55 m spacing on east + north.
- **Entry**: dark arch + overlapping box replaced by recessed double
  glass doors under a pale semi-elliptical inscribed stone panel
  (custom half-ellipse, lettering abstracted); diagonal artifact gone.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`ff57b1fac0ac0e24a29825194f7d751cecdb64d51eb66dcb8bb14991d4a02e42`,
6,651 triangles); rerunning `sculpt.py` clean (candidate deleted first)
reproduces it. `render.png` (east+north, render_fit az -45 el 14, the
1984 photo viewpoint) plus a NW check were viewed against the
nomination photos: buff walls, clean arch/oculus rhythm, corbelled
cornice, entry stone and hip pitch all read as photographed. Status
remains held pending independent re-judge; front-matter heights above
are the stage-3 values for the coordinator to update.

## Judge reviews

# Judge review — 84000162 Masonic Temple

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
README/`sculpt.py` compared against the nomination Section 7 text
(including continuation sheet) and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 1820 Capitol Ave., Cheyenne, Laramie County, Wyoming.
  GERS `4b669ae2-bd0b-4697-b08c-88bbf14016ae` v1.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000162.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000162.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/84000162
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `1acb03bd17cbcd472044aad36a12f9ad8aa8b2a07e37400f5d58383ecf185e3d`).
- footprintProblem: `none` — named footprint, point-in-footprint,
  33.3 × 40.8 m outline with southwest step tracking the modified U plan
  (1929 stage addition inside the matched footprint).

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: the model ships with quality noted and
iteration continues.

## Reasoning

Three stories, east/north temple-bay rhythm (paired first floor, coupled
round-head second floor with oculus under raised arches, paired third
floor), smaller coupled windows over the entry, watertable/belt course
and intersecting hips are all present and regular — no complexity added
without evidence. Against the 1984 east+north photo, however, the
moderately pitched hip renders as a near-flat dark slab, the corbelled
cornice that mirrors the second-story arches is only a row of tiny
brackets, and the coupled windows inside their pale arch surrounds
distort into irregular dark blobs rather than two clean round-head
sashes.

**Largest discrepancy:** color/materials — the buff brick renders dark
red-brown with high-contrast pale trim, so the temple reads as a red-brick
block; the entry likewise loses its semi-elliptical inscribed stone
feature, showing a dark arch with a diagonal slash instead of the pale
stone panel under the raised semicircular brick arch.

**Stage-5 fixes:** lighten the walls to true buff brick and tone the arch
surrounds/bands toward brick (voussoir read, not pale stone); raise the
hip pitch and show the intersecting east–west/north–south hips and west
parapet; rebuild each second-story bay as two regular round-head sashes
with a clean oculus; give the cornice real brick corbelling; put a pale
semi-elliptical stone panel (lettering abstracted) in the entry arch and
remove the diagonal artifact.

---

## Independent stage-5 re-judge — 2026-12-31

Independent re-judge (did not sculpt or fix this model). Render,
README and `sculpt.py` compared against nomination Section 7 and
photos in the shared Wyoming NPS cache (no new NPS fetch).
Candidate identity verified: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`ff57b1fac0ac0e24a29825194f7d751cecdb64d51eb66dcb8bb14991d4a02e42`).
footprintProblem: `none` (unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. Ship-everything applies regardless.

Coupled round-head second-story bays with oculi are now clean and
regular, walls are lighter, and the entry stone panel is present.
But against the 1984 east+north photo the intersecting hips still
render as one near-flat dark slab with no legible ridge/valley
structure, the corbelled cornice is only a row of small pale ticks
rather than the deep brick corbel table mirroring the arches, and
the walls still read medium brown rather than buff brick.

**Largest regression / discrepancy:** roof/cornice — the raised
hip does not read as the moderately pitched intersecting hips in
the photos, and the new corbel blocks read as pale dentil ticks
detached from the eave; entry doors still merge into one dark
mass under the panel.

**Next fixes:** steepen/define the intersecting hips and west
parapet; deepen the cornice into continuous brick corbelling in
wall tone; lighten walls to true buff; separate the entry doors.
