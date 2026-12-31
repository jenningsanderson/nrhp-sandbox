---
nrhp_ref: '16000229'
name: Dean Morgan Junior High School
state: wyoming
county: Natrona
city: Casper
address: 1440 South Elm St.
gers_id: 6409a05a-ff9d-45fa-8bbb-00d7535adf04
status: finished
footprint_problem: none
lon: -106.33040995500001
lat: 42.83590531
eave_height_m: 9.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000229
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.33040995500001
  lat: 42.83590531
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000150000006f76b52627955ac00650e7e50b6b45403cd79c282e955ac0ad1e8bc80b6b4540185dde1c2e955ac00363d8bc056b45401c0ea6bc31955ac08ceabead056b45402e347cb031955ac089a18b3cff6a45404b47ef0a33955ac07764ac36ff6a4540e0efbcf932955ac0056c0723f66a45401e1db2dc2d955ac08e210038f66a454060de2dda2d955ac01d3e44fef46a4540fea3ca8b27955ac08fb16e17f56a45407b21d39027955ac03a1d6dc1f76a4540ceba90581c955ac00ac7e2edf76a4540a43be3561c955ac0d5fbd703f76a4540d7d4c3e116955ac0f370a719f76a454071b092ea16955ac014d9bdcbfb6a4540be4a3e7617955ac0ea5910cafb6a45407db7d49c17955ac01090d4e70f6b454063635e471c955ac01c9ab2d30f6b4540809312271c955ac05ac1cafcfe6a454033a31f0d27955ac0f5577ecffe6a45406f76b52627955ac00650e7e50b6b4540
  bbox:
  - -106.3312404
  - 42.8356016
  - -106.3295216
  - 42.8364229
publishable: true
held_reason: null
---

# 16000229 - Dean Morgan Junior High School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement); candidate = stage 3, hash-verified.
Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and compared with
the nomination photos/satellite. No generic generator, no photo textures,
no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's;
not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (Section 7 read; photos viewed)

Text+Photos fetched sequentially (paced) to the shared Wyoming NPS cache
2026-12-30. Photos PDF is a 1,965-byte placeholder; the colour photos
embedded in the Text PDF (SE entry corner, south, west 1955, NW 1955/1994,
north, east, interiors) and the 2014 satellite image in the nomination were
viewed. Section 7: International Style, wire-cut blond brick in common
bond, flat membrane roofs with concrete coping (except 1994 gym),
recessed window bands per floor divided by cast-concrete piers, pebbly
concrete sills, insulating panels above squarish aluminium windows,
standard two-leaf doors with sidelights/4-light transoms under flat
aluminium awnings, exposed basement on the north/west slope. Original
1951-53: two-storey classroom L along S. Elm (east leg) and W. 15th
(south leg), one-storey entry/office projection wrapping the SE corner
(six-light window sets, aluminium DEAN MORGAN JUNIOR HIGH SCHOOL sign,
stacked sandstone planter/walls, steps + 2006 ramp), 15th Street entrance
at the south leg's west end with stair panel strip east of it, rear bands
on all faces, north-end door with awning and brick windbreaks. 1955 west
addition: cafeteria/auditorium + kitchen south (loading dock, west kitchen
door with awning/windbreaks, original bell), band room west (three
recessed rectangles, north doors on raised deck), gym + locker rooms
north (gym higher, shallow gable, single north door). 1994 auxiliary gym
north of the 1955 addition: smoother/darker blond brick, shallow gable
with aluminium edge, blank walls with recessed brick panels, two west
doors, oversized garage door north, paired door east.

## Match decision / footprintProblem (complex/merged scrutiny)

Top candidate accepted: point-in-footprint, score 90.0, 7,136.7 m2,
140 x 91 m bbox, Overture height 5.96 m, unnamed. The huge outline was
scrutinised as a possible merge: it is exactly this one multi-stage school
— the nomination satellite matches the polygon step for step (east leg,
south leg, SE projection, 1955 west block stepping north, 1994 aux gym),
and the interior of the L (parking court) is correctly NOT filled by the
footprint. It is a single merged-complex outline, not a merge with another
building, so footprintProblem: **none** (single value); the section
splits and heights inside the outline are from Section 7 + satellite +
photos and are the model's main uncertainty. Anchor is the footprint ring
vertex-mean and lands on the south leg's north edge at the parking court:
unverified.

## Stages

1. Massing: original east/south legs, SE entry projection, 1955 cafeteria
   strip + south block + band room + gabled gym, 1994 aux gym with shallow
   gable, all decomposed on the single Overture outline.
2. Openings/features: recessed window bands with insulating panels on
   south/east/rear elevations, exposed basement windows, entry projection
   window sets/doors/awnings/sign band/sandstone planter, 15th St and
   north-end and kitchen doors with awnings/windbreaks, bell, band-room
   rectangles/deck doors, aux-gym recessed panels/doors/garage door.
3. Materials/refinement: concrete coping bands (aluminium edge on 1994
   gym), sill bands, cast-concrete piers on south/east, foundation bands,
   entry steps/ramp, rooftop vent. Candidate = stage 3.

## Palette / heights

Blond brick walls (brick texture), grey membrane roofs, dark
glass/panels, pale concrete trim. Original eave 9.6 m (two storeys +
exposed basement, photo proportion; Overture 5.96 m is a complex mean
across one-storey sections); entry projection 4.4 m, cafeteria 5.2 m,
1955 south block 6.4 m, band room 6.2 m, 1955 gym ridge 9.3 m, 1994 aux
gym ridge 9.4 m.

## Gaps

- Section boundaries/heights inside the single outline are inferred from
  Section 7, satellite and photos; the footprint does not separate them.
- South entry-projection strip in the footprint is shorter than the
  text's "about one-third of the south elevation"; modelled to footprint.
- Sign lettering not modelled as text; sign band only.
- Slope/exposed-basement grade change modelled as foundation band +
  basement windows, not terrain.

## Judge reviews

# Judge — 16000229 Dean Morgan Junior High School (stage 3)

Independent judge, did not sculpt. Evidence: README (Section 7 + colour
photos embedded in nomination Text PDF: SE entry corner, south, west
1955, NW 1955/1994, north, east; 2014 satellite), sculpt.py,
render.png (SE view). No Overpass.

Identity: CORRECT — single Overture footprint GERS
6409a05a-ff9d-45fa-8bbb-00d7535adf04, point-in-footprint at 1440 South
Elm St., Casper; 7,136.7 m2 outline matches nomination satellite step
for step (original L, SE entry projection, 1955 west block, 1994 aux
gym), parking court inside L correctly unfilled — one multi-stage
school, not a merge with another building. Anchor ring vertex-mean on
parking-court edge, unverified.

footprintProblem: none

Verified candidate.gltf byte-identical to rounds/stage-3.gltf
(sha256 7ca3e9200020424cd20aa58c94e88be747775191e25d0de05437615ef81e8429).

| Category | Score /5 |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 4.0 |
| **Mean** | **3.6** |

Verdict: PASS

Pass-bar: mean 3.6 >= 3.5, no category < 3, footprint 4.0 >= 3 — met.

## Largest discrepancy

Recessed window bands read as rows of small dark dots in render rather
than continuous bands: squarish windows + insulating panels above +
cast-concrete piers merge/wash out, and blond wire-cut brick reads flat
grey, so the International Style banding that identifies the school is
weak at map scale. Secondary: section splits/heights inside the single
outline are inferred (footprint does not separate them); south entry
projection holds 4 window sets vs 6 in text (modelled to footprint);
sign lettering absent (band only); 1994 darker/smoother brick not
distinguished; slope/exposed basement is foundation band, not terrain.

## Fixes (optional, not pass-blocking)

1. Strengthen band reading: darker recess strip behind windows/panels,
   paler piers/sills, warmer blond brick; darker tone for 1994 gym.
2. Enlarge entry-projection window sets/sign band legibility at SE
   corner; sandstone planter in sandstone tone, not dark accent.
3. Keep section heights as-is unless photo/satellite re-measure
   contradicts them; do not invent splits beyond evidence.

Regression/detail check: stage 3 adds coping/sill/foundation bands,
south/east piers, entry steps/ramp, rooftop vent over stage 2 — no
silhouette regression; shallow gables on both gyms, flat membrane
roofs elsewhere, blank 1994 walls with recessed panels, and regular
band rhythm all match evidence, no over-complicated windows.
