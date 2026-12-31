---
nrhp_ref: '05000703'
name: Park Addition School
state: wyoming
county: Laramie
city: Cheyenne
address: 1100 Richardson Court
gers_id: d7c6b397-798b-4008-880a-df025c0c098b
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
footprint_evidence: top candidate d7c6b397-798b-4008-880a-df025c0c098b v2 named 'Park
  Addition' (OSM+Microsoft ML Buildings, 646.2 m2, height 4.92 m, score 109.7, point-in-footprint,
  name-sim 0.79); T-plan outline 26.2x30.3 m, but south block 26.2x9.1 m vs documented
  80x25 ft (24.4x7.6 m) and the truncated-hip northern component (46x60 ft) plus ca.1949
  flat addition (72x36 ft) are merged into one 19.5x21 m rectangle, split in the model
  at the documented roof change
lon: -104.8338152
lat: 41.1426488
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000703
sculpt: sculpt.py
anchor:
  lon: -104.8338152
  lat: 41.1426488
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000009000000ae0c4f545b355ac09481a8a0479244402f69311d5f355ac0f3b7f3b347924440d565e7235f355ac0cd22145b419244401c12adcb5f355ac0325e4e6441924440407562c55f355ac075e382d83e9244401f9a1eb95a355ac01bb226bb3e9244409c001eac5a355ac02c595f6e419244402b734e475b355ac02c595f6e41924440ae0c4f545b355ac09481a8a047924440
  bbox:
  - -104.8339719
  - 41.1425394
  - -104.8336592
  - 41.1428132
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000703 - Park Addition School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential, no 429); Section 7 read, photos viewed. 1921 1-1/2 story side-gabled English-bond red brick school (80 ft E-W x 25 ft N-S) with truncated hipped northern component (46x60 ft), raised basement, asphalt shingles, exposed decorative rafter ends, light-brick belt course/watertable, full-height advance pavilion with pedimented semi-circular-arch entry, fanlight and sidelights, decorative brickwork/corbeling, terra-cotta sign band ('Park Addition School') and end-gable medallions, large boarded window bays flanking the pavilion, five basement windows a side, bricked-in end-gable bays with corbelled triangular lintels; ca.1949 parapeted flat-roof lighter-brick addition (72x36 ft) on the north, all bays boarded (vacant at nomination). Photos: south front, front+west, front+east, north rear+east.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[05000703] top candidate d7c6b397-798b-4008-880a-df025c0c098b v2 named 'Park Addition' (OSM+Microsoft ML Buildings, 646.2 m2, height 4.92 m, score 109.7, point-in-footprint, name-sim 0.79); T-plan outline 26.2x30.3 m, but south block 26.2x9.1 m vs documented 80x25 ft (24.4x7.6 m) and the truncated-hip northern component (46x60 ft) plus ca.1949 flat addition (72x36 ft) are merged into one 19.5x21 m rectangle, split in the model at the documented roof change. footprintProblem: `wrong-shape`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: south side-gabled block with recessed wings, advance pavilion with cross gable, truncated-hip northern component, 1949 flat parapeted addition. 2 Openings/features: boarded south bays, basement fives, arched fanlight entry with sidelights/steps, pavilion upper window and medallion, bricked end-gable bays with medallions, hip-component side windows, boarded 1949 bands and rear door, brick and two round metal chimneys. 3 Materials: light belt course/watertable and foundation bands, corbelled cornice bands, terra-cotta sign panel, exposed rafter ends, parapet cap. Render (SE, south front + east gable, matching the front+east nomination photo) viewed: pavilion, boarded bays, basement rhythm, medallions and flat 1949 block read against the photos; brick texture carries the red-brick colour.

## Palette / heights

red brick walls (brick texture carries the colour), dark asphalt-shingle roofs, pale boarded-bay/terra-cotta trim, dark glass. Heights: eave 5.4 m, pavilion gable 8.6 m, estimated from photos/footprint height 4.92 m.

## Gaps / unmodelled complex members

Single-building listing; the 1949 addition is part of the listed building and is modelled. Sign lettering abstracted to a panel; decorative brick patterning abstracted to corbel blocks; boarded bays modelled as pale panels per nomination-era photos. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.1, footprintProblem
`wrong-shape`; largest discrepancy the giant pale boarded slabs and
unboarded basement/side glass), with `sculpt.py` edited by hand only —
embedded `FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county
index untouched, judged `rounds/stage-1..3.gltf` preserved
byte-for-byte (the script now builds only the stage-5 candidate):

- **Boarded bays shrunk and inset**: dark boarded upper + pale
  boarded/bricked lower, divided in three by brick piers, with visible
  horizontal boarding divisions, per the south-front photos.
- **Every window boarded pale**: basement fives, hip-component side
  windows and end-gable bays all boarded with divisions — no dark
  unboarded glass remains.
- **Roof break**: side-gable ridge lowered 8.0 → 7.7 m, truncated hip
  lowered (eave 5.35 m, top 7.15 m) with pale flashing/valley strips
  at the junction, so the two roofs no longer merge into one mass.
- **Entry articulated**: fanlight, boarded sidelights, divided door
  leaf, keystone and arch surround inside the arch; sign-band
  lettering ticks added.
- **1949 addition**: dark-over-pale boarded banding with pale piers,
  boarding divisions and a lighter-brick wainscot strip on the east,
  north and west elevations (single shared wall material, so the
  lighter brick is carried by the pale trim system).

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`1fe8b1fc6784900d274cc7ea48d8ff5ccbb0c7db5bfb2c58e34db5b1d6669d68`,
3,850 triangles); rerunning `sculpt.py` clean (candidate deleted
first) reproduces it. `render.png` (SE, south front + east gable,
render_fit az 45 el 14) and a NE render were viewed against the
nomination photos: segmented boarded bays, boarded basement rhythm,
articulated entry and banded 1949 block read as photographed. Status
remains held pending independent re-judge.

## Judge reviews

# Judge review — 05000703 Park Addition School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 1100 Richardson Court, Cheyenne, Laramie County, Wyoming.
  GERS `d7c6b397-798b-4008-880a-df025c0c098b` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000703.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000703.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000703
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `3675f43a79c554c582d97be30d6b633d12cff535db2791026507ded7f8558095`).
- footprintProblem: `wrong-shape` — named, point-in-footprint T-plan, but
  the south block is oversize (26.2×9.1 m vs documented 80×25 ft =
  24.4×7.6 m) and the truncated-hip northern component (46×60 ft) plus
  ca.1949 flat addition (72×36 ft) are merged into one 19.5×21 m
  rectangle; the model splits them only at the roof change.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.1** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: it ships with quality noted.

## Reasoning

The south side-gabled block, full-height advance pavilion with arched
entry, light belt course, end-gable medallions and bricked bays, raised
basement rhythm, and parapeted flat 1949 block are all present and the
building is recognisable against the south-front and front+east photos.
But the side-gable and truncated-hip roofs merge into one oversized
dark roof mass, swallowing the documented break between the 80×25 ft
front block and the 46×60 ft northern component.

**Largest discrepancy:** the boarded window bays flanking the pavilion
render as giant pale slabs running nearly eave-to-belt-course, far
taller and plainer than the inset boarded bays in the photos, while the
basement and east-side windows render as dark unboarded glass —
Section 7 and the photos show every bay boarded over in the vacant
building. The pavilion arch likewise reads as one huge dark void
rather than a pedimented entry with fanlight and sidelights.

**Stage-5 fixes:** shrink and inset the boarded bays with visible
boarding divisions; board the basement and side windows pale like the
photos; separate the truncated hip from the side gable with a real
roof break and lower the merged roof mass; give the entry a distinct
fanlight, sidelights and door leaf inside the arch; lighten the 1949
addition's brick against the original and add its boarded banding on
the east elevation.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Render compared against nomination Section 7/photos in the shared Wyoming
NPS cache. Candidate identity verified: `candidate.gltf` is byte-identical
to `rounds/stage-5.gltf` (sha256
`1fe8b1fc6784900d274cc7ea48d8ff5ccbb0c7db5bfb2c58e34db5b1d6669d68`).
footprintProblem: `wrong-shape` (unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3
(footprint fit 2.5 from the wrong-shape merged outline also fails).
Ship-everything applies regardless: it ships with quality noted.

The boarded bays are now segmented dark-over-pale with brick piers, the
basement fives and side bays are boarded pale as photographed, and the
entry has a distinct fanlight, sidelights and divided door inside the
arch. The pavilion, medallions, belt course and parapeted 1949 block all
read against the south-front/front+east photos.

**Largest regression / remaining discrepancy:** the side-gable and
truncated-hip roofs still merge into one oversized dark roof mass — the
flashing/valley break does not read in the render — and the boarding
divisions protrude as stray dark dashes on the east gable and side walls,
while the 1949 addition's east banding renders as dark unboarded-looking
glass rather than pale boarding.
