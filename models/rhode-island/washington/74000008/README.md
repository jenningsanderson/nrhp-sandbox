---
nrhp_ref: '74000008'
name: Block Island North Light
state: rhode-island
county: Washington
city: New Shoreham
address: Sandy Point (off N end of Corn Neck Rd.)
gers_id: 5af55d42-8ec2-46ec-b16a-7d6459509de6
overture_version: 3
status: finished
held_reason: null
lon: -71.57584795
lat: 41.22757825
eave_height_m: 7.6
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000008.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000008.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000008
sculpt: sculpt.py
anchor:
  lon: -71.57584795
  lat: 41.22757825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0 (Block Island fetch, cache-washington-5/overture-block-island.json)
  footprint_wkb_hex: 0103000000010000000500000031da99f8d9e451c0232d95b7239d4440e95212c8dbe451c06b97db62239d4440cb811e6adbe451c0c7dadfd91e9d44401409a69ad9e451c07f70992e1f9d444031da99f8d9e451c0232d95b7239d4440
  bbox:
  - -71.57592010498047
  - 41.227500915527344
  - -71.57577514648438
  - 41.22765350341797
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e2e1e4d1-ac63-45f2-bd4f-66aa96e1b927
  judge_agent: fb8fbe15-22bf-477f-92b3-31b9efc494a2
  fix_agent: 89a063c9-ff25-4196-b35b-05e8f7c40ecd
  rejudge_agent: fac90659-2114-4452-b55e-67274de771c6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 74000008 — Block Island North Light

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate
(hash-identical), standalone run verified 2026-12-31. Rendered
facade-facing from NE (photo viewpoint, z-buffer) and compared with
nomination photos (`render.png`).
**Held, publishable false — independent judge HELD stage 3 at
3/3/3/3/4=3.2 (footprintProblem none, identity confident); stage-5 fix
awaiting independent re-judge, no new score claimed.**

## Match decision (Block Island rematch)

The earlier unmatched status was an artefact of the statewide candidate
pool excluding Block Island. In the Block Island Overture 2026-12-16.0
fetch there is a **named** footprint `5af55d42-8ec2-46ec-b16a-7d6459509de6`
v3, name "Block Island North Light", height 17.0, a 9.3×15.4 m rectangle
(144 m²), centroid ~26 m SW of the NRHP point
(-71.575693751, 41.227779251), edge ~17 m. Name, height, and size converge:
documented main block 30 ft (9.14 m) wide matches the footprint width; the
extra depth is the rear single-storey kitchen ell, so the main block is
modelled at documented 9.14×10.06 m in the north part and the ell inset
narrower to the south. Two tiny unnamed footprints 12–14 m from the NRHP
point (81adb418, ~14 m²; dbb29a6c, ~5 m²) are outbuilding/rescue-station
elements and were explicitly not conflated with the lighthouse (the
nomination's frame "Skipper's quarters" is a separate building).

## Evidence (nomination Section 7 read; photos viewed)

- 1867 lighthouse on Sandy Point, northern extremity of Block Island;
  two-and-a-half-storey main block 30'×33' of 18-inch granite with heavy
  Italianate masonry window/entrance treatment, single-storey kitchen ell
  to rear, fireproof ¾-inch iron tower dominating the northern gable over
  the central entrance, Paris Fresnel lantern, light 61 ft above sea level.
- Photo 1 (from NE) viewed: granite gabled block, arched sash (4 upper
  front, central door + 2 lower), black iron octagonal tower with railed
  gallery and glazed lantern on the ridge, brick chimney behind tower.
  Detail photo: tower corbelled over the gable, "1867" date panel, small
  tower windows. All modelled at documented scale; openings proud of walls,
  long walls/roofs panelized ~1.2–1.5 m, explicit baseColorFactor on every
  material (granite ashlar / slate / black iron / pale stone trim).
- No Mapillary imagery used, so no Mapillary attribution applies.

## Stages

1. Massing: documented main block + inset ell, N–S ridge, corbelled iron
   tower base, octagonal shaft, gallery, lantern, finial to 17.0 m,
   chimney.
2. Identity/openings: arched Italianate sash front/sides/ell/rear, centre
   door + steps, gable light, tower window/date panel, gallery railing,
   lantern glazing with mullions.
3. Materials/refinement: granite foundation, string course, cornice,
   tower corbels, ridge caps; explicit documented colours.
5. Fix round (judge largest discrepancy: oversized black tower box
   intersecting the front roof slope/gable with token corbels): tower
   rebuilt narrower — 2.7 m square base with chamfered corners (~29% of
   the 9.2 m facade, photo ~30%), 2.64 m octagonal shaft — seated over
   the gable on two large stepped corbel brackets flanking the gable
   light with a connecting lintel band, base bottom clear of the roof
   slopes so no black shard crosses the front slope. Invented side
   windows removed: east elevation is blank ashlar above with one small
   lower rear opening (Photo 1); west/ell/rear openings had no evidence
   either way and were removed rather than mirrored (blank elevations
   are an evidence-based omission, not a claim the real building has no
   openings there). Segmental-arch wider sash with heavy stone
   architraves, coherent quad-strip glazing (no fan shards) on windows
   and lantern; '1867' date panel dark on the base east side face
   (detail photo), not a pale slab on the tower front; ball finial;
   stone chimney with arched cap close behind the tower; light grey
   metal roof (both photos) replacing dark slate; cooler grey granite
   replacing warm taupe; stone foundation band. Ell widened 6.8 -> 7.6 m:
   no direct evidence for ell width exists in text/photos; 7.6 m stays
   inset from the 9.3 m footprint width and is stated as an assumption,
   not evidence. Front bay rhythm and documented dimensions preserved.
   Explicit baseColorFactor on every material incl. extra glass/stone/
   iron-panel; walls/roofs panelized ~1.2-1.25 m; openings proud.

## Judge reviews

# Judge review — 74000008 Block Island North Light (stage 3)

Independent judge (did not sculpt this model). Judged against nomination
Section 7 text and photos in cache-washington-3 (`q74000008-1.png` view from
northeast toward front facade, `s74000008-3.png` tower detail). Candidate
hash verified: `candidate.gltf` sha256
`0bdb85569dc4181f75fcfb203765591f23b3cd89835ad728d4df27e25d0a9f24`,
identical to `rounds/stage-3.gltf`. Judge renders (own azimuth renderer,
facade-facing): `cache-washington-3/judge-74000008-views.png`
(camera az 45/0/225/90). Renderer outlines exaggerate panelization; scores
below are on geometry/materials, not on the outline style. Wall texture is
not reproduced by the judge renderer, only explicit baseColorFactors.

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: The signature iron tower is an oversized black box/octagon intersecting the front roof slope and gable, with token corbels, instead of the narrower corbelled tower in the photos.
footprintProblem: none

Pass bar (mean >= 3.5, no category < 3, footprint fit >= 3) is not met:
mean 3.2.

## Identity / footprint fit — 4/5

Identity is confident: named Overture footprint `5af55d42` v3
"Block Island North Light", height 17.0. Footprint measured 9.32 x 15.41 m
(144 m2). Documented main block 30 x 33 ft = 9.14 x 10.06 m; the model
builds 9.2 x 10.05 m in the north part with a 6.8 m-wide single-storey ell
to the south, total depth 15.25 m, so it fits the rectangle without being
inflated to it. Width/depth convergence is real. Docked one point because
the plain rectangle gives no evidence for the ell being inset to 6.8 m
(rather than nearer full width) and the ell form is therefore assumed, and
because the NRHP point sits ~26 m NE of the footprint centroid (locator
offset, not a match problem given the name). footprintProblem: none.

## Massing / roof — 3/5

Right: 2.5-storey granite main block, N-S ridge, single-storey rear (south)
kitchen ell, tower over the northern gable/entrance, eave 7.6 m, ridge
10.7 m, finial 17.0 m = Overture height. Lantern centre ~14.35 m is
plausible against the documented light 61 ft (18.6 m) above sea level for a
low Sandy Point site. Wrong: tower shaft diameter 3.7 m and square base
3.4 m wide (37% of the 9.2 m facade) read too wide and squat against the
photos, where the tower is roughly 30% of facade width and rises more
cleanly from the ridge; the square base (z 8.6-11.0, proud of the front
face) cuts a large black triangular shard across the front roof slope in
the az-45 view and hangs as a flat black slab over the gable in the az-0
view. Ell massing is plausible but unverified by any photo.

## Openings / bays — 3/5

North front rhythm is correct and matches Photo 1: centre arched door,
2 lower windows, 4 upper windows with the inner pair closer together,
small gable light. Against that: (1) the east elevation in the
from-northeast photo is essentially blank ashlar at upper level (one small
lower opening toward the rear), but the model invents 3 upper + 2 lower
arched windows on BOTH side elevations — complexity without evidence, and
directly contradicted on the east side; (2) window arches are too pointed/
Gothic and narrow versus the segmental-arch Italianate sash with heavy
masonry architraves in the photo; (3) glazing renders as alternating
black/pale fan shards rather than a single sash surface. Ell and rear
openings are invented (no photographic evidence either way).

## Features — 3/5

Present: octagonal gallery deck with railing posts/rail, glazed lantern
with mullions and bands, conical cap, finial, string course, cornice band,
foundation band, entrance steps, chimney behind tower. Wrong/shrunk:
corbels are four small dangling boxes instead of the two large brackets
flanking the gable light that carry the tower in the detail photo; the
"1867" date panel is a pale slab on the tower front merged with the tower
window (detail photo shows the date on the tower base side face, dark on
iron); tower window is a pale shard; finial is a plain box, not the ball
finial in Photo 1; chimney is a roof-grey box with an oversized pale slab
cap, where the photo shows a stone chimney with a rounded/arched cap close
behind the tower. Lantern glazing shards (alternating pale/black triangles)
instead of continuous glazing behind mullions.

## Materials / colour — 3/5

Explicit baseColorFactor on every material; no beige/uncoloured default.
Granite wall factor (0.62,0.58,0.52) reads warm taupe-brown in renders —
darker/browner than the pale grey granite ashlar in the photos. Roof
(0.30,0.32,0.35) dark slate contradicts the light-toned (metal) roof in
both photos. Black iron tower, pale trim, dark glazing are right in
principle. Foundation/string-course bands use roof/trim colours and read
as thin stripes rather than masonry.

## Regression / detail notes

- Window regularity: front rhythm regular and photo-true; side elevations
  add a regular invented rhythm the photo contradicts — the classic
  complexity-without-evidence regression.
- Silhouette details vs photos: gallery/lantern/cap silhouette correct in
  outline; finial shape (box vs ball), chimney cap (slab vs arched stone),
  and tower-base corbelling all wrong at silhouette level.
- No blank-wall painter failure on the front; shard glazing and the black
  roof-slope shard at the tower base are the rendering-visible defects.
  Building is not inflated to a merged footprint.

## Concrete fix list (stage 5)

1. Rebuild tower narrower (~2.6-2.8 m shaft, square-with-chamfered-corners
   plan per detail photo), seated on the ridge without intersecting the
   front roof slope as a black shard; two large corbel brackets flanking
   the gable light; date panel dark, on the base side face; ball finial.
2. Remove the invented east upper windows (blank per NE photo); justify or
   remove west/ell/rear openings from evidence, do not mirror by default.
3. Segmental-arch, wider sash with heavy architrave; single-surface glazing
   (no fan shards) on windows and lantern.
4. Light grey metal roof colour; paler grey granite; stone chimney with
   arched cap placed close behind the tower as photographed.
5. State ell width evidence explicitly or widen toward the footprint width.

## Independent re-judge — stage-5

Independent re-judge (did not sculpt/fix this model). Candidate verified:
`rounds/stage-5.gltf` and `candidate.gltf` both sha256
`db6f44b25fa6a7d37b965015bb1191bfecaf533345b3c5c900c9a27fe06313f1`.
Judged against nomination Section 7 (30x33 ft granite main block, heavy
Italianate masonry treatment, single-storey rear kitchen ell, iron tower
over the northern gable) and cache-washington-3 photos `q74000008-1.png`
(from NE) and `s74000008-3.png` (tower detail). Own z-buffer renders
(not the painter renderer, so no pane-clipping artefact):
`cache-washington-3/judge2-74000008-stage5-zbuffer.png` — stage-3 NE for
regression comparison, stage-5 cam-az 0 (N front) / 35 (NE, photo
viewpoint) / 90 (E) / 180 (S rear) / 270 (W), elevation 16 deg.

Re-judge scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: West, rear and ell elevations are completely blank — an evidence-based omission, but the real ell/rear certainly had openings, so those faces read unfinished.
footprintProblem: none

Pass bar met: mean 3.8 >= 3.5, no category < 3, footprint fit 4 >= 3.
Identity remains confident (named Overture footprint, documented
9.14x10.06 m main block in the 9.3x15.4 m rectangle, height 17.0).

### Fix claims verified

- Tower narrower and seated correctly: 2.7 m chamfered base / 2.64 m
  octagonal shaft = ~29% of the 9.2 m facade, matching the photos
  (~30%) and a clear regression improvement on stage-3's 3.7 m shaft /
  3.4 m base. In the NE and front renders there is no black shard across
  the front roof slope; the base sits over the gable on two large stepped
  corbel brackets flanking the small gable light, as in the detail photo.
  The brackets still read slightly leg-like from dead front, but their
  size, spacing and the lintel band between them are photo-consistent.
- Invented side windows removed: east elevation is blank ashlar above
  with one small lower opening toward the rear (NE/east renders), exactly
  the Photo 1 evidence; the stage-3 mirrored 3+2 arched windows on both
  sides are gone. No complexity without evidence remains.
- Segmental-arch sash with heavy pale architraves and coherent
  single-surface glazing (centre mullion + meeting rail) replaces the
  pointed Gothic arches and fan-shard glazing; front rhythm (centre door,
  2 lower, 4 upper with inner pair closer, gable light) is preserved
  from stage 3 with no bay-rhythm regression.
- Date panel is now a dark panel on the base east face (visible in the
  east render), not a pale slab on the tower front; no legible "1867"
  numerals are modelled, which is acceptable at this scale. Ball finial
  replaces the box finial. Stone chimney with arched cap sits close
  behind the tower as photographed (cap reads small/flat-ish from the
  east, but form and material are right).
- Colours explicit on every material and now photo-true: light grey
  metal roof (was dark slate), cooler pale-grey granite (0.66,0.65,0.62;
  was warm taupe), black iron, dark glass, grey stone foundation. Roof
  is at the pale end of the photo range but not contradicted by it.
- Ell widened 6.8 -> 7.6 m and explicitly labelled an assumption (no
  direct evidence; still inset ~0.85 m/side from the footprint width).
  Honest labelling, not evidence — this plus the assumed ell form is why
  footprint fit stays 4, not 5.

### Regression / detail pass vs stage-3

Silhouette improved in every checked detail: narrower tower, corbels,
ball finial, arched chimney cap, no roof-slope shard, no shard glazing,
no invented side rhythm. Nothing stage-3 had right was lost (front bay
rhythm, gallery/lantern outline, documented dimensions, 17.0 m total).
Remaining detail nits, none below-bar: lantern cap cone is steeper than
the shallow cap in Photo 1; gallery rails are thin solid bands rather
than open rails (read correctly from the side, would read as discs from
directly above); trim/architrave contrast against the granite is low.

### Blank elevations — evidence-based omission, scored as a defect

West, rear and all ell faces have no openings at all (az 180/270
renders). This is honestly documented as "no evidence either way" and is
preferable to stage-3's invented, photo-contradicted rhythm, so it is
not a complexity-without-evidence regression. But a kitchen ell and rear
work/store rooms certainly had doors/windows, so as a shipped model
these faces are unfinished; that caps openings/bays at 3. It does not
block PASS: the photographed elevations are correct and the omission is
labelled, not smoothed over. Any future photographic evidence for the
west/rear/ell should be added as a further round rather than guessed.
