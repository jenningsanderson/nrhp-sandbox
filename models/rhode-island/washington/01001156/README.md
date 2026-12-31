---
nrhp_ref: '01001156'
name: Hygeia House
state: rhode-island
county: Washington
city: New Shoreham
address: Beach Ave.
gers_id: 6991fd7d-f1c1-4e15-88f4-496e4c9ce907
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; provisional nearest-only Block Island match 6991fd7d v2 (119m2,
  centroid 11.6m WSW of NRHP point, SW-facing long facade); shape/size/orientation
  convergence, no name/address convergence; identity provisional pending judge/address
  confirmation
lon: -71.5713585
lat: 41.17793275
eave_height_m: 5.9
total_height_m: 9.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001156
sculpt: sculpt.py
anchor:
  lon: -71.5713585
  lat: 41.17793275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0 (Block Island fetch, cache-washington-5/overture-block-island.json)
  footprint_wkb_hex: 01030000000100000005000000fd4cbd6e91e451c0044e5bc8c8964440ebad81ad92e451c0599aa5aec69644405798bed790e451c025d5d237c49644406937fa988fe451c0d0888851c6964440fd4cbd6e91e451c0044e5bc8c8964440
  bbox:
  - -71.57146453857422
  - 41.1778564453125
  - -71.57125854492188
  - 41.178009033203125
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; provisional nearest-only Block Island match 6991fd7d v2 (119m2,
    centroid 11.6m WSW of NRHP point, SW-facing long facade); shape/size/orientation
    convergence, no name/address convergence; identity provisional pending judge/address
    confirmation
  sculptor_agent: e2e1e4d1-ac63-45f2-bd4f-66aa96e1b927
  judge_agent: fb8fbe15-22bf-477f-92b3-31b9efc494a2
  fix_agent: 89a063c9-ff25-4196-b35b-05e8f7c40ecd
  rejudge_agent: fac90659-2114-4452-b55e-67274de771c6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001156 — Hygeia House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no stage-4,
judge gate), `stage-5.gltf` (fix round). Stage-5 = candidate
(hash-identical), standalone run verified 2026-12-31. Rendered
facade-facing from front-east (Photo 1 viewpoint) and compared with
nomination Photo 1 (`render.png`).
**Held, publishable false, identity provisional (footprintProblem
unsure-match) — independent judge HELD stage 3 at 2/2/3/3/2=2.4;
stage-5 fix awaiting independent re-judge, no new score claimed. Not
confirmed as Hygeia House.**

## Match decision (Block Island rematch, provisional)

The earlier unmatched status was an artefact of the statewide candidate
pool excluding Block Island. Candidates in the Block Island Overture
2026-12-16.0 fetch around the NRHP point (-71.571236006, 41.177981607):

- **6991fd7d-f1c1-4e15-88f4-496e4c9ce907 v2 (chosen, provisional):** unnamed
  12.5×9.5 m rectangle, 119 m², centroid 11.6 m WSW of the NRHP point,
  nearest edge 6.1 m — by far the nearest building. Long axis NW–SE, long
  facade facing SW (~222°), consistent with the nomination's "faces south,
  overlooking Harbor Pond" from the neck between Trim's Pond and Harbor
  Pond, west of Beach Ave. Size fits the documented form: 12.5 m
  accommodates the four-bay + centre-entrance main block plus the east
  mansard stair tower; 9.5 m accommodates main depth plus the wrap porch.
  The documented form is therefore inset within the rectangle.
- c861215d (~255 m², 16.4×15.5 m near-square, centroid 40 m SE): rejected —
  too large and too square for this small hotel, much farther.
- 81058880 (~192 m² complex polygon, centroid 52 m NE): rejected — size/
  shape and distance do not fit.
- ecf2155a (~381 m² complex polygon, centroid 57 m S): rejected — far too
  large/complex.

Honesty flag: this is a nearest-footprint assumptive match with
shape/size/orientation convergence but **no name or address convergence**
(score-equivalent below the ≥34 bar), so identity is **provisional** and
the model is held. If a judge or address check contradicts it, the model
must not ship as Hygeia House.

## Evidence (nomination Section 7 read; Photo 1 viewed)

- 1885/1907 large clapboard wood-frame hotel, high mansard roof,
  wrap-around porch, faces south over Harbor Pond; two storeys front,
  three rear, main block four bays + centre entrance bay, mansard stair
  tower east (1998, replacing a rear tower), cut-stone foundation.
- Paired eave brackets, flat window frames/heavy molded lintels on
  consoles, 2/2 sash, shallow-gable dormers with segmental-arch windows,
  porch plain columns/turned balusters on brick piers, arch-top front
  door. Photo 1 (south front + east side): white clapboard, dark mansard
  with four front dormers + tower dormer, white wrap porch with stairs,
  two brick chimneys. Materials: stone foundation, wood weatherboard,
  asphalt roof. Openings proud of walls, long walls/mansard panelized
  ~1.2–1.4 m, explicit baseColorFactor on every material.
- No Mapillary imagery used, so no Mapillary attribution applies.

## Stages

1. Massing: main block + east tower inset in footprint, panelized mansard
   roofs, wrap-porch deck/roofs, two chimneys.
2. Identity/openings: four bays + centre arch door, tower/west/rear
   windows (rear three storeys), shallow-gable dormers front/tower/rear,
   porch columns/rails/stairs, eave brackets.
3. Materials/refinement: cut-stone foundation (taller at rear), brick
   porch piers, corner boards, eave/porch fascia bands; explicit colours.
   Facade-render check caught an inverted mansard slope and buried dormers
   in stages 1-2; corrected in the stage-3 candidate (dormers proud of
   slope, porch roof panelized without segment overlap).
5. Fix round (judge largest discrepancy: unproven identity plus
   too-tall/narrow model with pointed spire-like tower mansard): identity
   NOT resolved by this round — footprint_problem corrected to the valid
   enum `unsure-match`, identity remains provisional pending a Beach Ave
   / Plat 5 Lot 113 parcel-address check; the model must not ship as
   confirmed Hygeia House. Geometry: widened/lowered within the
   footprint (12.45 m porch width, eave 5.9, mansard top 8.55, tower
   8.85, chimney tops = total 9.25; front width:height ~1.4:1 toward
   Photo 1's ~1.5:1, footprint constrains closer); tower mansard
   truncated with a 1.2 m flat cap near main-roof height instead of a
   spire point; even bay/dormer rhythm (4 bays + centre entrance bay
   evenly spaced, dormers over window bays); smaller windows with white
   flat frames, heavy lintels on consoles, 2/2 read, coherent quad-strip
   glazing (no X/fan shards); segmental-arch dormer windows under
   shallow gables; tower east windows tall/narrow/offset at both levels;
   open porch — thin deck on brick piers with visible undercroft (solid
   skirt removed), thin porch roof with white fascia, taller columns;
   real paired eave brackets; grey cut-stone foundation and rear stone
   storey (not roof-black); brick chimneys with stone caps, total height
   reconciled. Rear elevation is from text only (three storeys; rear
   Photo 2 blank/overexposed in cache) — rear and west openings are
   inferred, labelled as such. Explicit baseColorFactor on every
   material incl. extra glass/stone/brick; walls/mansard panelized
   ~1.2-1.3 m; openings proud.

## Judge reviews

# Judge review — 01001156 Hygeia House (stage 3)

Independent judge (did not sculpt this model). Judged against nomination
Section 7 text and photos in cache-washington-1 (`01001156-ph-01.png`
south front + east side; `01001156-ph-02.png` rear view is blank/
overexposed in cache and could not be used). Candidate hash verified:
`candidate.gltf` sha256
`da521f0c0a980d7324bcc898d984d4b612deda77cc96b579e4125f9ea2ca49ea`,
identical to `rounds/stage-3.gltf`. Judge renders (own azimuth renderer,
facade-facing): `cache-washington-1/judge-01001156-views.png`
(camera az 180/225/135/45). Renderer outlines exaggerate panelization;
scores are on geometry/materials. Note: README front matter
`footprint_problem: provisional-identity` is not a valid enum value; this
review uses the valid value below.

Final scores: 2/2/3/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Identity is unproven — a nearest-only footprint match with no name/address convergence — and the model built on it is too tall/narrow with a pointed spire-like tower mansard instead of the truncated mansard in Photo 1.
footprintProblem: unsure-match

Pass bar (mean >= 3.5, no category < 3, footprint fit >= 3) is not met:
mean 2.4, three categories below 3, footprint fit 2.

## Identity assessment — probably Hygeia, not established

For this footprint (`6991fd7d` v2, unnamed, 12.54 x 9.53 m, 119 m2):
it is by far the nearest building to the NRHP point (centroid 11.6 m WSW,
nearest edge ~6.1 m; independently re-measured from the Block Island
Overture fetch — the next buildings are 40 m SE / 255 m2 near-square,
52 m NE / 192 m2 complex, 57 m S / 381 m2 complex, all too large and far
for this small hotel, so a neighbour hypothesis fits worse). Long axis
NW-SE with the long facade facing SW (~222 deg) is consistent with
"faces south, overlooking Harbor Pond" on the neck between Trim's Pond
and Harbor Pond west of Beach Ave. Size is the right order for the
documented form (main block + east tower + wrap porch can be inset in
12.5 x 9.5 m).

Against: no name or address convergence at all; the plain rectangle shows
none of the tower/porch articulation, and the model inset within it leaves
the NE quadrant of the rectangle empty (tower depth only to v=2.6 vs main
rear v=4.6), so either the footprint is a simplified roof outline or it is
not this building's outline. Proportions also strain: Photo 1's front
width-to-height (porch to mansard top) is roughly 1.5:1, the model's is
12.5:10.2 = 1.23:1 — either the real front is wider than 12.5 m, the
model is too tall, or this is a smaller neighbour. Conclusion: likely
Hygeia, but identity is NOT established; footprintProblem: unsure-match.
It must not ship/publish as confirmed Hygeia House without an address/
parcel check (nomination: Beach Avenue, Plat 5 Lot 113).

## Massing / roof — 2/5

Right arrangement: mansard main block, east mansard stair tower slightly
taller, wrap porch front + east return, two chimneys, 2 storeys front /
3 rear in intent. Wrong silhouette: the tower mansard (inset 1.15 m on a
2.2 m-wide tower) comes to a sharp spire/witch-hat point in the az-225
view, where Photo 1 shows a truncated mansard with a flat top at near
main-roof height — a signature-feature silhouette error. Overall too
tall/narrow (eave 6.8 m, mansard top 10.2 m, tower 10.6 m, chimney tops
11.3 m despite stated total 10.6 m); mansard reads as half the building
height. Porch deck is a solid box to the ground (white skirt), where the
photo shows an open raised deck on piers with visible undercroft.

## Openings / bays — 2/5

Counts are right (4 front bays + centre arch door, tower window, 4 front
dormers + tower dormer) but execution is poor: bays/dormers cluster in
pairs (-5.0, -3.2, gap, 0.0, 1.9) instead of the even rhythm across the
front in Photo 1; windows are oversized black rectangles (0.9-0.95 x
1.65-1.75 m) with X/fan shard glazing, no readable flat frames, heavy
molded lintels or consoles, and no 2/2 sash read; dormer windows are
rectangular with pointed pediments instead of segmental-arch heads under
shallow gables. East tower side windows are centred single openings where
the photo shows tall narrow windows offset on the tower's east face at
both levels. Rear openings (3 storeys x 3) are plausible from text but
unverifiable (rear photo blank in cache).

## Features — 3/5

Present: wrap porch with columns, rails, front and east stairs, dormers
front/tower/east/rear, eave brackets, corner boards, fascia bands, brick
porch piers. Wrong: porch roof is a thick black shed band dominating the
facade (photo: thin, near-flat roof with white fascia, dark top barely
visible) and porch columns read short against it; eave brackets are tiny
irregular shards, not readable paired brackets; solid porch skirt hides
the piers/open undercroft; chimneys are black boxes with oversized pale
slab caps instead of taller stone/brick stacks. Stair/rail placement is
broadly photo-consistent.

## Materials / colour — 3/5

Explicit baseColorFactor on every material; no beige/uncoloured default.
White clapboard (0.95,0.94,0.90) and dark asphalt mansard (0.16,0.16,0.18)
match Photo 1. But the roof colour is reused for foundation, porch piers
and chimneys, so the cut-stone foundation renders near-black — at the rear
a 2.5 m black band that reads as a black storey with white-outlined
windows (az-45 view), contradicting "cut stone" and the 3-storey rear
elevation. Porch skirt/deck white-solid and black porch roof compound the
contrast error.

## Regression / detail notes

- Window regularity: bay/dormer rhythm is paired/clustered, a regularity
  regression against the even photo rhythm; shard X-glazing on every
  window.
- Silhouette details: tower mansard spire vs truncated mansard is the
  worst silhouette error; chimney slab caps and black porch band also
  distort the outline. No finial/cupola (correctly absent — removed 1907).
- No blank-wall painter failure; building is inset in, not inflated to,
  the footprint — but that inset itself is part of the identity doubt
  (empty NE quadrant).

## Concrete fix list (stage 5, after identity check)

1. Verify identity first: Beach Ave frontage / Plat 5 Lot 113 parcel and
   address convergence for `6991fd7d`; if it fails, rematch — do not
   iterate this model as Hygeia. Fix README `footprint_problem` to a valid
   enum value (`unsure-match` until verified).
2. Truncate the tower mansard to a flat top near main-roof height; lower/
   widen overall proportions toward the photo's ~1.5:1 front ratio (or
   document why the footprint constrains this).
3. Even bay/dormer rhythm; narrower windows with white flat frames, heavy
   lintels on consoles, 2/2 sash read, single-surface glazing;
   segmental-arch dormer windows under shallow gables.
4. Open porch: deck on brick piers with visible undercroft (remove solid
   skirt), thinner/lighter porch roof with white fascia, taller columns;
   readable paired eave brackets.
5. Grey cut-stone foundation (not roof-black), rear ground floor as a
   stone storey with proper windows; stone/brick chimneys without slab
   caps; reconcile stated total height with actual 11.3 m chimney tops.

## Independent re-judge — stage-5

Independent re-judge (did not sculpt/fix this model). Candidate verified:
`rounds/stage-5.gltf` and `candidate.gltf` both sha256
`73f4db10cde6af97a27e081691ee22cafafefd9ab4b542e244c4e3503f69f2e6`.
Judged against nomination Section 7 (clapboard hotel, high mansard,
wrap-around porch, faces south over Harbor Pond, two storeys front /
three rear, four-bay main block + centre entrance bay, east mansard
stair tower, cut-stone foundation, paired eave brackets, flat frames /
heavy molded lintels on consoles / 2/2 sash, shallow-gable dormers with
segmental-arch windows, plain porch columns and turned balusters on
brick piers, arch-top door) and cache-washington-1 Photo 1
`01001156-ph-01.png` (south front + east side; rear Photo 2 blank/
overexposed in cache, unusable). Own z-buffer renders (not the painter
renderer, so no pane-clipping artefact):
`cache-washington-1/judge2-01001156-stage5-zbuffer.png` — stage-3
cam-az 180 for regression comparison, stage-5 cam-az 180 (S, photo-ish)
/ 222 (SW front) / 135 (SE tower) / 45 (NE rear) / 270 (W), elevation
16 deg.

Re-judge scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Identity is still unproven — nearest-only footprint with no name/address convergence (Beach Ave / Plat 5 Lot 113 parcel check still owed) — so this must not ship as confirmed Hygeia House however good the geometry gets.
footprintProblem: unsure-match

Pass bar not met: mean 3.0 < 3.5 and footprint fit 2 < 3. The geometry
improved materially over stage-3 (2/2/3/3/2 = 2.4), but identity alone
keeps this HELD.

### Identity conclusion — probably Hygeia, not established (unchanged)

Nothing in stage-5 changes the match evidence: unnamed 12.5x9.5 m
rectangle `6991fd7d` v2, centroid 11.6 m WSW of the NRHP point, nearest
edge ~6.1 m, next candidates far larger/farther, long facade facing SW
consistent with "faces south, overlooking Harbor Pond", size right for
main block + east tower + wrap porch inset within it. Against: no name
or address convergence, plain rectangle with no tower/porch
articulation, and the model still leaves the NE quadrant empty (tower
depth to v=2.6 vs main rear v=4.6; blank tower rear wall in the az-45
render). Conclusion stands: likely Hygeia, identity NOT established,
footprintProblem: unsure-match. It must not ship/publish as confirmed
Hygeia House until the Beach Avenue frontage / Plat 5 Lot 113 parcel
and address check is done; if that fails, rematch rather than iterate.

### Fix claims verified, with reservations

- Widened/lowered: eave 5.9, mansard top 8.55, tower 8.85, chimney
  tops = total 9.25 (stage-3's unreconciled 11.3 m chimney tops are
  fixed); front ratio ~12.5:8.85 = 1.4:1, closer to Photo 1's ~1.5:1
  and honestly footprint-constrained. No longer too tall/narrow.
- Tower mansard truncated with a flat cap near main-roof height — the
  stage-3 spire/witch-hat silhouette error is gone. Reservation: inset
  of only 0.5 m over 2.6 m of height makes the tower mansard very steep
  and the flat cap small, so from the front it still reads as a steep
  truncated pyramid standing proud of the main mansard, taller and
  narrower than the photo's tower roof.
- Even bay/dormer rhythm: the four window bays + centre entrance bay
  are evenly spaced (1.82 m module) and dormers sit over the window
  bays; the stage-3 paired/clustered rhythm is fixed. The central
  dormer gap is the entrance bay and is consistent, though Photo 1's
  dormers look more evenly spread across the front than over-window
  placement gives. Windows are smaller with white flat frames, heavy
  lintels on consoles and a readable 2/2 division, coherent glazing, no
  X/fan shards; segmental-arch dormer windows under shallow gables;
  tower east windows tall/narrow/offset at both levels as photographed.
- Open porch: solid skirt removed, thin deck on brick piers with
  visible undercroft, thin roof with white fascia, taller columns,
  rails and stairs photo-consistent. Reservations: the piers protrude
  past the deck edge and read as saturated red-brown stilts with the
  deck floating (photo: lower, quieter piers on a slope), and the dark
  porch-roof top still forms a heavy black band across the facade in
  elevated views where Photo 1 shows a thin, pale porch roof — the
  white fascia helps only from low angles.
- Paired eave brackets are now real paired brackets at each bay
  (readable in the az-180 render, if slightly tooth-like); grey
  cut-stone foundation and rear stone storey replace the roof-black
  band (az-45 rear now reads as a stone ground storey with windows,
  three storeys as documented); brick chimneys with stone caps replace
  black slab-capped boxes, though they are squat — barely 0.5 m of
  stack shows above the mansard top versus the taller stacks in
  Photo 1. Colours explicit on every material: white clapboard, dark
  asphalt mansard, grey stone, brick, dark glass — photo-true except
  the porch-roof top and pier saturation noted above.

### Regression / detail pass vs stage-3

No regression: spire tower, clustered bays, shard glazing, solid porch
skirt, black foundation band and slab chimney caps are all fixed and
nothing stage-3 had right (counts, wrap porch, dormers, no cupola) was
lost. Complexity-without-evidence remains on the unphotographed faces:
rear 3x3 windows + 3 rear dormers and west windows are inferred from
text (three-storey rear) but their counts/placement are invented and
labelled inferred — acceptable as labelled inference, but it caps
openings at 3, as does the blank tower rear wall. Blank-elevation
check: no blank-wall painter failure; the only truly blank face is the
tower rear, which is part of the identity doubt above.

### Remaining fix list (stage 6, identity first)

1. Identity before geometry: Beach Ave frontage / Plat 5 Lot 113
   parcel-address check for `6991fd7d`; if it fails, rematch — do not
   iterate or ship this as Hygeia. Until verified, keep
   footprintProblem: unsure-match, publishable false, identity
   provisional in every record.
2. Soften the tower mansard: larger inset / lower tower top so the
   truncated cap reads wider and nearer main-roof height as in Photo 1,
   without returning to a spire point.
3. Porch: pull piers back under the deck edge, desaturate brick, lower
   deck or add a foundation wall behind the undercroft so it stops
   reading as stilts; pale/thin the porch-roof top so it stops forming
   a black band (Photo 1 porch roof reads light).
4. Taller, narrower brick chimney stacks above the mansard top;
   consider spreading front dormers toward Photo 1's even spread if
   that can be done without breaking the over-window logic — document
   either way.
