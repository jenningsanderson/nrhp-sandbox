---
nrhp_ref: '05000541'
name: Waimea Elementary School (Building N)
state: hawaii
county: Hawaii
city: Kamuela (Waimea)
address: HI 19, Kawaihae Rd. TMK (3)6-5-07:3
gers_id: daf6944d-26f1-4ca2-a77a-7997edcbdb28
status: finished
held_reason: null
lon: -155.6699636
lat: 20.0205615
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000541
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 6c01d218-1250-4736-b9c9-7dcbe2662e3b
  judge_agent: 3e502f40-10d8-4cc6-9d80-1776b2edf474
  fix_agent: f5cee1ca-cb0e-46a5-94dd-b033e9954551
  rejudge_agent: 8cd5ae3b-63c4-4cb2-82f2-4bf7e7d13663
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.6699636
  lat: 20.0205615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001609b7c6717563c0b221495a3b053440b71a2323717563c0f51c476238053440bbfda83c707563c0961d876643053440bb48fce56e7563c06a728cbf480534401dd25e336f7563c0552305604d053440a06527cd707563c01d65b3d9470534401609b7c6717563c0b221495a3b053440
  bbox:
  - -155.6701387
  - 20.0203916
  - -155.6697874
  - 20.0207119
publishable: true
---

# 05000541 - Waimea Elementary School (Building N)

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

1915 plantation-style school, 7 classrooms (hall 157x28 ft, 11 ft walls), south 8-ft porch lanai with 12 chamfered 6x6 posts at 8-ft spacing and 3-ft balustrade, end storage rooms (15 ft W / 12 ft E) with 6/6 windows, corrugated-metal gable E-W with second 4/12 pitch over lanai, 3-ft gable overhangs, semicircular louvered gable vents, north 7 sets of four 6-7x3 ft windows, vertical T&G siding, lava-rock post foundation. Photos viewed (SE front, NW corner, foundation, interior).

## Match decision

Chosen daf6944d (423.3 m2, point-in-footprint, score 90): 44.8 m long axis at 32 deg vs 157 ft (47.9 m) hall; area matches classroom core (47.9x8.5=409 m2), lanai/storage modelled within/just beyond outline, flagged. Building moved 2002 to HPA Village Campus; orientation in footprint is NE-SW, nomination E-W/south-lanai description is pre-move/approximate. Other candidates are neighbouring campus buildings.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.

## Palette / heights

Eave 3.9 m, total 6.2 m (evidence in sculpt.py/README above).

## Gaps

Footprint outline is a bent hexagon; modelled as rectangle core+lanai. Colour assumed cream from B/W photos. Lanai entry gaps not cut in rail.

## Stage 5 (fix round, re-judge pending)

Addressing the independent judge's largest discrepancy first: the
building no longer sits grounded on a solid band. Floor, walls, storage
rooms and lanai deck are raised to 0.65 m on discrete dark lava-rock
foundation posts (perimeter and end rows, open beneath), with the 2x6
drip apron band dividing posts from siding all round. The two defined
lanai entries (bays between the 1st-2nd posts from each end, one section
from the storage rooms) now have balustrade gaps and entry steps up to
the raised lanai; balusters densified toward the ornate vernacular rail.
North window sets varied per text (four classrooms 7x3 ft, three 6x3 ft,
sill 2'6 above the raised floor); which four classrooms are the larger
is not stated in the nomination, so the alternating assignment is
unverified. Gable vents made truly semicircular (arch height = radius).
Gable overhangs deepened to 0.9 m toward the stated 3 ft (also matching
the 32-in north eave). Length shortfall noted, not forced: modelled
42 m vs the 157 ft (47.9 m) hall; the footprint long axis is 44.8 m and
model corners already fall outside the bent-hexagon outline, so
lengthening would worsen footprint fit. Quality verdict unchanged
(HELD, re-judge pending).

## Judge reviews

# JUDGE — 05000541 Waimea Elementary School (Building N)

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt); sculptor was a different agent (see README front matter).

Evidence: Nomination Text Section 7 (pp.1-2) + Photos viewed (SE front from Kawaihae Rd, NW corner, lava-rock foundation detail, interior). Digitized, B/W. Render (lanai side) + opposite (north) elevation viewed.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Long plantation school, main gable + second 4/12 pitch over 8-ft lanai, end storage rooms: form reads. But building sits on the ground; photos/text show it raised on lava-rock foundation posts with drip apron. Model length 42 m vs 157 ft (47.9 m) hall. |
| Openings/bays | 3.5 | North 7 sets of 4 windows regular and correct in count (opposite elevation); uniform size vs text's four 7x3 ft + three 6x3 ft classroom sets. Storage 6/6 end windows present. Lanai classroom doors modelled, but the two defined lanai entries (one section from storage rooms) are not expressed and rail has no entry gaps. |
| Features | 3.0 | 12 lanai posts at regular rhythm, balustrade, semicircular-vent approximation (arch shape) at gable ends present. Foundation posts/lava rock absent; balustrade is a plain rail vs ornate vernacular balusters; 3-ft gable overhangs understated. |
| Materials/color | 3.0 | Cream vertical-board + grey corrugated roof assumed from B/W; lava-rock foundation not differentiated; trim/apron not distinct. |
| Footprint fit | 3.0 | Bent-hexagon footprint modelled as rectangle core+lanai; two model corners fall outside the outline; lanai/storage within/just beyond outline as flagged. Moved-building orientation caveat stands. |

Mean: 3.20 — Verdict: **HELD** (pass bar mean>=3.5, none<3, footprint>=3).

Largest discrepancy: Grounded solid foundation band vs raised lava-rock post foundation clearly shown in NW-corner and foundation-detail photos.

Specific fix instructions:
- Raise floor/walls on discrete lava-rock posts with 2x6 drip apron, open beneath, per foundation photo; keep lanai deck at raised level with entry steps/gaps at the two lanai entries.
- Vary north window set sizes (7 ft vs 6 ft classrooms), cut rail gaps at entries, make gable vents truly semicircular, deepen gable overhangs toward 3 ft.

Regression/detail pass: Window regularity: exemplary regular 7x4 rhythm, no regression; north groups merge visually at render scale but geometry is regular. Silhouette: raised-post base missing. No over-complication.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: Section 7 pp.1-2 + Photos (SE front from Kawaihae Rd,
NW corner, lava-rock foundation detail, interior; B/W, digitized).
Viewed `render.png` (lanai side) and opposite (north) elevation rendered
from `candidate.gltf` (= stage-5, hash-identical); compared with
`rounds/stage-3.gltf`.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Long plantation school, main gable + second 4/12 pitch over 8-ft lanai, end storage rooms, gable overhangs deepened toward 3 ft, now raised off ground. Model 42 m vs 157 ft (47.9 m) hall; roof planes still dominate the low walls at render scale. |
| Openings/bays | 4.0 | North 7 sets of 4 windows, regular, now varied 7x3 ft vs 6x3 ft per text (assignment of which four unverified, as noted); storage 6/6 end windows; lanai entries expressed with rail gaps and steps. North windows read very tall/dark vs boarded frames in NW photo. |
| Features | 3.5 | Discrete foundation posts, open beneath, 2x6 drip apron all round, 12 lanai posts, densified balusters, truly semicircular gable vents. Posts are plain dark blocks — no wood post/brace on lava rock as in foundation-detail photo; ornate baluster finials still not expressed; entry steps read detached at the ends. |
| Materials/color | 3.5 | Cream vertical-board + grey corrugated roof plausible from B/W; lava-rock posts and apron now differentiated from siding. Colour remains assumed; post material is tone only. |
| Footprint fit | 3.0 | Unchanged: bent-hexagon footprint modelled as rectangle core+lanai, corners outside outline, length shortfall not forced; moved-building orientation caveat stands. |

Mean: 3.50 — Verdict: **PASS** (pass bar mean>=3.5, none<3, footprint>=3),
exactly at the bar.

Largest remaining discrepancy: Length/footprint — 42 m modelled vs
47.9 m stated hall on a bent-hexagon outline the rectangle corners already
breach; next is foundation-post form (blocks vs wood post/brace on lava
rock, Photo 7).

Regression/detail pass vs stage-3: No regression — 7x4 north rhythm and
12-post lanai rhythm stay regular, window-size variation is text-based,
raised base corrects the grounded silhouette. No over-complication.
