---
nrhp_ref: '05000704'
name: Churchill Public School
state: wyoming
county: Laramie
city: Cheyenne
address: 510 W. 29th St.
gers_id: cbdf73fe-f617-427d-b0ec-006f3ed8191b
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: wrong-shape
footprint_evidence: top candidate cbdf73fe-f617-427d-b0ec-006f3ed8191b v2 named 'Peak
  Wellness Center for Youth & Family' (OSM+Microsoft ML Buildings, 1655.0 m2, height
  5.64 m, score 90.0, point-in-footprint); rotated outline 70.5x53.2 m merges the
  1911 original (95x65 ft = 29x19.8 m), 1951 addition (140x50 ft = 42.7x15.2 m) and
  auditorium into a stepped blob whose front plane does not match the documented components,
  which are rooted inside the outline envelope at documented sizes
lon: -104.8271676
lat: 41.1431207
eave_height_m: 11.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000704
sculpt: sculpt.py
anchor:
  lon: -104.8271676
  lat: 41.1431207
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000001b00000020ddbefdef345ac094707c48539244403672dd94f2345ac024a7655a519244405f16c90df5345ac097a542e158924440cafacdc4f4345ac0614ac9175992444071c6d56df5345ac05ac9d81a5b924440527c7c42f6345ac078584d7c5a924440a663ce33f6345ac0a8aed74f5a924440cfdc43c2f7345ac044030c2659924440a75599cef3345ac0e481c8224d92444018288469f3345ac038dc476e4d924440e32e675bf2345ac09ef5df394a92444084e4ae6ff1345ac0215e32e94a924440a9eedb5af0345ac09481a8a047924440c20b6cdfed345ac0a514747b499244401af27453ef345ac0c62066e54d924440091456cfee345ac0616f62484e92444056dfafb8ee345ac0b41199034e92444016b13ed4ec345ac0489d256d4f9244404b68dce5ec345ac0e9c2fea14f924440c95e4ab8eb345ac0b952cf825092444034886aa5eb345ac0306fc449509244402fff7cb6e9345ac000b7ddba51924440a65df179ea345ac0c90d750e549244400b0c59ddea345ac0a032a3c4539244403ad274d1eb345ac0bc3fdeab56924440b5b39e10f0345ac0b2135e825392444020ddbefdef345ac094707c4853924440
  bbox:
  - -104.827622
  - 41.1428109
  - -104.8267647
  - 41.1434053
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000704 - Churchill Public School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31 (paced, sequential, no 429); Section 7 read, photos viewed. 1911 2-1/2 story tan brick Prairie School/American Foursquare school (95 ft E-W x 65 ft N-S), flat tar-and-gravel roof, stepped brick parapet, tall central brick chimney, thin concrete cornice above second-story windows and band below first-story windows, garden-level basement, three-segment facade with recessed centre, segmental-arch entry with keystone, twin-leaf doors/sidelights/multi-pane transom, incised 'Churchill' name panel, banks of six windows in the advanced east/west segments (garden-level fours), paired centre windows with centred six-light unit above the entry, identical side entrances with window above, rear banks with centred fire exit and steel fire escape; 1951 one-story flat-roof brick addition on the west (140x50 ft) with glass-block upper walls, vent windows below and a gable-roofed auditorium at the south end. Photos: SE front, NW rear, SW addition front, front+NE side, entry detail.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[05000704] top candidate cbdf73fe-f617-427d-b0ec-006f3ed8191b v2 named 'Peak Wellness Center for Youth & Family' (OSM+Microsoft ML Buildings, 1655.0 m2, height 5.64 m, score 90.0, point-in-footprint); rotated outline 70.5x53.2 m merges the 1911 original (95x65 ft = 29x19.8 m), 1951 addition (140x50 ft = 42.7x15.2 m) and auditorium into a stepped blob whose front plane does not match the documented components, which are rooted inside the outline envelope at documented sizes. footprintProblem: `wrong-shape`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: original flat-roof block with advanced front segments, recessed centre and stepped centre parapet; 1951 flat addition extending NW, connector, gabled auditorium projecting SE. 2 Openings/features: banks of six front/rear, garden fours, arched entry with steps, paired centre windows, side entrances, rear fire exit/stairs/rail, glass-block addition panels with vents, auditorium medallion and side door, tall chimney. 3 Materials: concrete cornice and first-story band, foundation band, stepped-parapet caps, name panel, addition parapet cap and pilasters. Render (SE front + NE side, matching the front+NE nomination photo) viewed: stepped parapet, recessed arched entry, six-banks, blank auditorium gable and low addition read against the photos; brick texture carries the tan-brick colour.

## Palette / heights

tan brick walls (brick texture carries the colour), grey tar-and-gravel flat roofs, pale glass-block/aluminium accent, concrete trim. Heights: original parapet 11.2 m, stepped centre 12.3 m, chimney 13.4 m, estimated from photos (footprint height 5.64 m is addition-weighted).

## Gaps / unmodelled complex members

Single-building listing; 1951 addition/auditorium modelled as part of the listed building. Name lettering abstracted to a panel; glass-block pattern abstracted to pale panels. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.1, footprintProblem
`wrong-shape`; largest discrepancy the blank 1951 addition wall and
auditorium gable), with `sculpt.py` edited by hand only — embedded
`FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county index
untouched, judged `rounds/stage-1..3.gltf` preserved byte-for-byte
(the script now builds only the stage-5 candidate):

- **Glass-block rhythm on both long walls** of the 1951 addition
  (SW and NE): multi-light glass-block upper panels with trim grids
  and dark vent windows below, in the regular pilaster rhythm.
- **Auditorium articulated**: glass-block panel with grid, medallion
  and door on the gable end; tall segmented windows on both sides —
  no longer a blank tan triangle.
- **Chimney raised** 13.4 → 14.8 m, well clear of the parapet, and
  the **stepped parapet deepened** (centre 12.9 m with intermediate
  steps and caps); name-panel lettering ticks added.
- **Connector strengthened**: taller/wider link block with parapet
  cap, glass-block windows and a linking band, so the addition reads
  attached.
- **Brick lightened** toward the documented tan.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`5615e4d55fe086bac5a0f8861818f949da0db6d55124e5c5ce1959615142173a`,
6,438 triangles); rerunning `sculpt.py` clean (candidate deleted
first) reproduces it. `render.png` (SE front + NE side, render_fit
az 45 el 14) and a SW render were viewed against the nomination
photos: glass-block addition walls, articulated auditorium, raised
chimney and stepped parapet read as photographed. Status remains held
pending independent re-judge; front-matter heights above are the
stage-3 values for the coordinator to update.

## Judge reviews

# Judge review — 05000704 Churchill Public School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render compared
against nomination Section 7 and photos in the shared Wyoming NPS cache
(no new NPS fetch; no Overpass).

- Identity: 510 W. 29th St., Cheyenne, Laramie County, Wyoming.
  GERS `cbdf73fe-f617-427d-b0ec-006f3ed8191b` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000704.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000704.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000704
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `02f45d3e42b707887315b87f427d59996e266e6868f8f8d4cb0cb5f47ad4e585`).
- footprintProblem: `wrong-shape` — point-in-footprint rotated outline
  (70.5×53.2 m) merges the 1911 original (95×65 ft), 1951 addition
  (140×50 ft) and auditorium into a stepped blob whose front plane does
  not match the documented components, which are rooted inside the
  outline envelope at documented sizes.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.1** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: it ships with quality noted.

## Reasoning

The 1911 block reads well against the SE-front photos: three-segment
facade with recessed centre, segmental-arch entry, banks of six in the
advanced segments on both stories, garden-level fours, concrete cornice
and band. The low 1951 addition and gabled auditorium are present at
roughly the right relative scale, and bay regularity is preserved.

**Largest discrepancy:** the 1951 addition's long SW wall — the
elevation the nomination photos show as brick half-walls with
multi-light glass-block upper panels and vent windows below — renders
as a long blank brown wall, and the auditorium gable is an equally
blank tan triangle; the glass-block rhythm that identifies the addition
is effectively absent from its principal elevation. The tall central
chimney is also only a stub above the parapet and the stepped parapet
barely steps, and the tan brick renders too dark brown.

**Stage-5 fixes:** put the glass-block upper panels with vent windows
below on both long walls of the 1951 addition, including its SW front;
articulate the auditorium gable/elevation instead of a blank triangle;
raise the central chimney well clear of the parapet; deepen the
stepped-parapet profile; lighten the brick toward the documented tan;
strengthen the connector so the addition reads attached, not detached.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Render compared against nomination Section 7/photos in the shared Wyoming
NPS cache. Candidate identity verified: `candidate.gltf` is byte-identical
to `rounds/stage-5.gltf` (sha256
`5615e4d55fe086bac5a0f8861818f949da0db6d55124e5c5ce1959615142173a`).
footprintProblem: `wrong-shape` (unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3
(footprint fit 2.5 from the wrong-shape merged outline also fails).
Ship-everything applies regardless: it ships with quality noted.

The 1951 addition now carries the glass-block upper panels with vent
windows in a regular pilaster rhythm, the auditorium gable is articulated
with panel, medallion and door, the chimney stands well clear of the
parapet, the stepped parapet reads, and the brick is lightened toward the
documented tan; the 1911 block's three-segment facade, six-banks and
garden-level fours remain regular against the SE-front photos.

**Largest regression / remaining discrepancy:** the auditorium gable is
now over-glazed — a large dark window grid where the photos/documentation
show a much plainer gable with glass-block character — and from the SE
render angle the addition's principal SW glass-block wall is largely
hidden behind the auditorium, so the headline fix is only partly visible;
the connector still reads as a recessed notch between the blocks.
