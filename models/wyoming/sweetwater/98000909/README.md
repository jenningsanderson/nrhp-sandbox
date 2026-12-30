---
nrhp_ref: '98000909'
name: Taliaferro House
state: wyoming
county: Sweetwater
city: Rock Springs
address: 106 Cedar St.
gers_id: 180bc421-963b-4d30-9a22-4efeac44df3d
status: held
lon: -109.21948102
lat: 41.58139837
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000909
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; complex-partial: contributing carriage house unmodelled,
    no verified footprint/position'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.21948102
  lat: 41.58139837
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000012b985530b4e5bc06e522c126eca4440640a31f20d4e5bc05e0718a76bca4440e2d28ca00c4e5bc0ee9f5d7468ca44405ae14c020a4e5bc06a2b9bde6aca444012b985530b4e5bc06e522c126eca4440
publishable: false
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: contributing carriage house unmodelled, no
  verified footprint/position'
---

# 98000909 - Taliaferro House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script = stage 5). Rounds in `rounds/stage-1..3.gltf`
plus `stage-5.gltf`; candidate hash = stage-5 hash (verified).
`render.png` re-rendered with `pipeline/render_gltf_png.py` (isometric,
front+east) and visually compared with the 1998 nomination photos
(front N, rear S, west). No generic generator, no photo textures.
Status: **HELD stage-3 (mean 2.8) / stage-5 PENDING-REJUDGE**,
complex-partial.

## Evidence

Section 7 + Photos PDF viewed. c.1907-12 2.5-storey rusticated sandstone
house 43'8 x 33'10, facade north to Cedar St, banded stone courses
(wide/narrow to belt course, then rusticated/smooth alternation),
bracketed hipped roof wide flared eaves, low hipped dormers N (3x
12-light fixed) + S (3x 8-over-8), brick chimneys east hip + NW ridge,
west bay 4 one-over-one, east bow 12 one-over-one fixed lights, north
oriel over flat-roof porch, triple + engaged Doric columns on low stone
walls, dentil entablature, beveled-glass door/sidelights/transom,
keystone flat arches, belt course as sill, south lug sills, basement
2 windows/side, south stair triple with diamond-leaded flanks, SE back
extension. Second contributing building: 1.5-storey sandstone carriage
house 37'6 x 21', steep gable, large N/S gable dormers, wood-shingle
gable ends, converted north entrance, metal shed enclosing south side.

## Match decision / footprintProblem

Accepted named candidate 'Taliaferro House' (score 64.9, 0.1 m);
footprint 15.6x12.7 m vs house 13.3x10.3 m (porch/bay/bow in outline),
main block at nomination dims inside it.
footprintProblem: **one-of-several / complex-partial** — carriage house
NOT modelled. Stage-5 re-check of match candidates: nearest SE candidate
(c66957d3, 15.0x12.4 m, 187 m2, ~30 m SE) is 2.6x the carriage house's
73 m2 plan and its identity is unverified (neighbouring house vs
carriage+metal-shed merged cannot be distinguished from available
evidence; no carriage-house photo or site plan in the nomination).
Modelling it there would be a guess, so the flag stays explicit and the
model remains HELD on completeness regardless of house quality.

## Stages

1 main block/hip/porch/bay/bow/SE extension; 2 columns/oriel/dormers/
windows; 3 stone courses/chimneys/brackets/keystones. Stage-3 judge:
HELD, mean 2.8 (massing 3.0, openings 2.5, features 3.0, materials 3.0,
footprint 2.5); largest discrepancy = absent carriage house (above).
5 (fix): east bow rebuilt as faceted arc with 12 lights (6 facets x 2);
west bay trapezoid with 4 windows (angled+front+angled); dormers shrunk
to low hipped form with flared eave slab, brackets, 3 windows each;
porch opened (low side walls only), triple + engaged Doric columns
thickened, dentil entablature, door sidelights/transom; oriel shallowed
+ corbels; regularised side/rear grid replaced with photo/text
fenestration incl. basement windows 2/side, stair triple + diamond
flanks, keystone arches, lug sills; chimneys dark brick, rescaled to
just above ridge; flared eave + brackets on all four sides; stone
coursing refined (rusticated base, banding change at belt course);
SE extension shed roof/door/window/stoop.

## Regression / detail check

Openings regular within type (bow lights even on facets, dormer triples,
bay rhythm); no unevidenced complexity; silhouette = bracketed hip,
2 low dormers, 2 chimneys, no extra dormers/finials. Render vs front
photo: porch/oriel/dormer/bow read; dormer is low, not a second roof.

## Palette / heights

Warm sandstone, dark shingle hip roof, pale trim, dark brick chimneys.
Eave 7.0 m, ridge 9.8 m by photo proportion.

## Gaps / unmodelled

Carriage house unmodelled (above, HELD reason); diamond leading as
cross mullions; stone coursing pattern simplified; retaining walls/
driveway/steps from street unmodelled.

## Judge reviews

# 98000909 Taliaferro House — Stage 3 Judge Review

Independent judge: I am not the sculptor; this is a separate critical review of the stage-3 candidate against cached nomination Section 7 and photos, README, render.png, and sculpt.py. Verified `candidate.gltf` is byte-identical to `rounds/stage-3.gltf` (md5 ebca5bd20b53d9784479eb1251331b10). Render triangulation/X-panel lines were not counted as geometry.

## Evidence summary
Section 7/photos: c.1907-12, 2.5-storey rusticated sandstone American Foursquare, about 43'8" x 33'10", north facade to Cedar St, banded stone courses changing at belt course/eave, bracketed hipped roof with wide flared eaves, hipped dormers north and south with three windows each, brick chimneys on east hip and near NW ridge, west bay with four windows, east bow window with twelve fixed lights, north oriel over a flat-roof porch on triple Doric columns/low stone walls, beveled-glass door/sidelights/transom, SE back extension. A second contributing building is the 1.5-storey sandstone carriage house, 37'6" x 21', with steep gable roof and large north/south dormers.

Identity flag: complex-partial
footprintProblem: one-of-several

The named house footprint supports the principal house, but the contributing carriage house has no separate candidate footprint and is unmodelled. An unmodelled principal complex resource must not be passed on the house's appearance. The house outline (15.6x12.7 m vs 13.3x10.3 m) also includes porch/bay/bow.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.8 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.8 < 3.5, Openings/Footprint < 3, and footprint 2.5 < 3.

## Largest discrepancy
The listed property is incomplete: the contributing sandstone carriage house — a substantial 37'6" x 21' second building, not a minor shed — is entirely absent, so the model represents only one of several principal resources.

## Other discrepancies
- East bow is a faceted prism with only three modelled lights against twelve one-over-one fixed lights; west bay has a flat slab roof and generic windows.
- North/south dormers are oversized wide blocks whose hip roofs merge into a second roof mass; dormer window types (north 12-light fixed, south eight-over-eight) and flared eaves/brackets are not distinguished.
- Oriel is a deep protruding box over a slab porch roof; triple Doric columns are thin sticks, engaged columns, dentil entablature, low stone porch walls, door sidelights/transom and steps are token or blocked by solid porch walling.
- East/west/rear upper windows are a regularised three-per-side grid, rear stair triple is a single panel, basement windows (two per side), diamond-leaded glass, keystone flat arches and lug sills are mostly absent.
- Chimneys are oversized/tall wall-coloured blocks rising well above the ridge rather than brick chimneys; eave brackets are ticks on two sides only.
- Banded stone is reduced to pale accent stripes at regular intervals; rusticated/smooth course changes, belt-course-as-sill and warm sandstone variation do not read. SE extension is a plain block.

## Fixes
1. Find/verify a carriage-house footprint or model it at nomination dimensions in its documented relative position (37'6" x 21', sandstone, steep gable, large N/S dormers, converted north entrance); keep complex-partial/one-of-several held status until it exists.
2. Rebuild east bow with twelve lights and west bay with four one-over-one windows and correct bay roof.
3. Shrink/reprofile dormers as low hipped dormers with correct window types, and rebuild porch/oriel: triple plus engaged Doric columns, dentil entablature, open porch, beveled door/sidelights.
4. Replace regularised side/rear grids with photo/text fenestration, add basement windows, stair triple/diamond glass, keystones and lug sills.
5. Make chimneys brick and correctly scaled, model flared bracketed eaves all around, and refine banded rusticated/smooth stone courses.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer) against SKILL.md judge
loop, README, sculpt.py, render.png, and cached nomination Section 7/photos.
Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`
(md5 931c81fd38e13f57081542e90a838a0f). Render triangulation/X-panel lines
were not counted as geometry or window muntins.

Identity flag: complex-partial
footprintProblem: one-of-several

The named house footprint supports the principal house, modelled at
nomination dimensions (13.3 x 10.3 m) inside the 15.6 x 12.7 m outline.
But the contributing 1.5-storey sandstone carriage house (37'6" x 21',
steep gable, large north/south dormers, converted north entrance, metal
shed enclosing the south side) is still entirely absent. The stage-5
re-check of the nearest SE candidate (15.0 x 12.4 m, 187 m2 vs the carriage
house's ~73 m2 plan, identity unverified) is a sound reason not to guess a
placement; it is not a reason to pass an incomplete complex. This model
must not pass on the house's improved appearance.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.9 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.9 < 3.5 and footprint 2.0 < 3. The
footprint score is lowered from stage 3's 2.5 because, with the house
itself now at nomination scale, the remaining footprint failure is purely
the missing second principal resource, which caps this category regardless
of house quality.

## Largest remaining discrepancy

The listed property is still incomplete: the contributing carriage house —
a substantial second building, not a minor shed — has no model, footprint,
or verified position, so the candidate represents only one of several
principal resources on lots 9–12.

Improved vs stage 3: yes for the house, mean 2.8 → 2.9 overall; the small
mean gain understates the house improvement because the completeness cap
now binds harder. No category regressed. Per-fix: (1) carriage house — not
done; candidate re-check documented and guessing correctly refused, but
the fix itself remains open and is the held reason. (2) east bow / west
bay — done in kind: bow is a faceted arc with 12 lights (6 facets x 2) and
reads as a bow in render, though its dark cap roof reads as a heavy
half-disc; west bay is a trapezoid with 4 windows (angled+front+angled).
(3) dormers/porch/oriel — partial: dormers are now low hipped with flared
slab, brackets and 3 windows each, no longer a second roof mass, but the
north dormer still reads narrow/small against the wide 3-window dormer in
the front photo and its 12-light fixed pattern does not read; porch is
opened with low side walls, triple + engaged columns, dentil entablature
and door sidelights/transom, though the triple columns render as dense
thin stripes and the entablature slab is heavy; oriel is shallower with
corbels and 3 windows. (4) fenestration — done in kind: regularised grid
replaced with photo/text side/rear windows, basement windows 2 per side,
south stair triple with diamond-leaded flanks (cross mullions only),
keystone arches and lug sills present but small. (5) chimneys/eaves/stone
— partial: chimneys are dark and correctly scaled just above the ridge
but share the roof material so brick does not read; flared eave + brackets
now run all four sides; stone coursing has the belt-course change and
rusticated base, but bands read as regular pale stripes on a brownish wall
rather than banded rusticated/smooth sandstone, and the SE extension
remains a plain shed-roof block.

Regression/detail check: no regression — openings are regular within each
type (bow lights even on facets, dormer/oriel triples, bay rhythm), no
unevidenced complexity was added, and the silhouette is a bracketed hip
with two low dormers and two chimneys, no extra dormers/finials, matching
the photos. Detail gaps: dormer window types (north 12-light fixed vs
south 8-over-8) are not distinguished in the render, diamond leading is
token cross mullions, and retaining walls/driveway/street steps are
unmodelled (acceptable, but the carriage house is not in that class).

Next fixes if HELD: (1) resolve the carriage house — verify or reject the
SE candidate footprint against address/lot evidence (lots 9–12, driveway
encircling the house, Walnut St. entrance) or model it at nomination
dimensions in a documented relative position; keep complex-partial held
status until it exists. (2) Widen the north dormer toward photo proportion
and distinguish its 12-light fixed windows from the south 8-over-8.
(3) Thicken/spread the triple porch columns so they read as Doric columns,
lighten the entablature, and give chimneys a distinct brick material.
(4) Soften the regular pale stone stripes toward banded rusticated/smooth
sandstone variation.
