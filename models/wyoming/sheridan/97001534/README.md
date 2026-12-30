---
nrhp_ref: '97001534'
name: Mount View
state: wyoming
county: Sheridan
city: Sheridan
address: 610 S. Jefferson St.
gers_id: e301be6e-67c2-4e03-81d2-3c093e21fb65
status: held
lon: -106.9620283
lat: 44.791512275
eave_height_m: 8.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001534.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001534.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001534
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; complex completed (house+carriage+storage) but main outline
    oversize vs documented; documented plan centred on unverified anchor
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.9620283
  lat: 44.791512275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000994869368fbd5ac04d4eed0c53654640d8c68e7c94bd5ac07c2eae4c536546408afb349394bd5ac0615bf56f4d654640994869368fbd5ac0b52b3e4f4d654640994869368fbd5ac04d4eed0c53654640
  bbox:
  - -106.9621933
  - 44.7914218
  - -106.961866
  - 44.7916046
publishable: false
gers_ids:
- e301be6e-67c2-4e03-81d2-3c093e21fb65
- 2b6fd843-2232-4c71-b038-45b28033243c
- 930e3daa-02ce-4f47-a9b9-7a4ee1b2b265
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; complex completed (house+carriage+storage) but main outline
  oversize vs documented; documented plan centred on unverified anchor
---

# 97001534 - Mount View

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone script builds stage 5 exactly). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement, judged), `stage-5.gltf` (fix round);
candidate hash = stage-5 hash (verified). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here.
Status: **HELD (stage 3, mean 2.6) — stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 pp.7-13 read; Nov 1996 Photos viewed (east front, entrance, NE,
SW). 1911-12 Prairie School 2.5-storey light-tan brick, approx 46 ft
square, reddish rock-faced ashlar foundation ~3 ft, red asphalt low hipped
roof, extended boxed eaves with off-white soffit/green molding/paired
corner brackets, small iron finial, four corbelled paneled brick chimneys
with sandstone caps, stepped-brick stringer and ballroom windows below the
cornice; east two-storey porch 11.5x19 ft (open portico, Tuscan pillars,
half-walls, sleeping porch above), south sun porch 14x19 ft, west entry
porch 11x23 ft, north porte cochere 14x17 ft with green arched panels.
West: 30x70 ft 1.5-storey tan-brick carriage house (ashlar foundation, red
hipped roof, central cupola, hipped dormers, chimney near south end);
north of it / NW of the house: 19.5x11 ft one-storey storage/chicken house,
hipped roof, south door flanked by windows, two north windows, no E/W
openings.

## Match decision / footprintProblem

Main house: chosen e301be6e (505.4 m2, v2, named 'Mount View', 2.9 m from
NRHP point, name-sim 1.00). footprintProblem: too-big — outline
25.9x20.2 m / 505 m2 is oversize vs documented body+porches (~290 m2);
the documented plan is centred on the unverified anchor and is NOT claimed
as a footprint fit; placement remains unestablished by this outline.
Carriage house and storage house now modelled at documented dimensions
centred in candidate outlines 2b6fd843-2232-4c71-b038-45b28033243c (v3,
248.0 m2, u -34.3..-22.3, v 0.6..22.9; documented 9.1x21.3 m vs outline
12.0x22.3 m) and 930e3daa-02ce-4f47-a9b9-7a4ee1b2b265 (v3, 27.6 m2,
u -22.7..-16.6, v 26.2..31.1; documented 5.9x3.4 m vs outline 6.1x4.9 m,
north of the carriage house as documented), both embedded in
`FOOTPRINTS`. Complex-partial thereby resolved as far as evidence allows;
both secondary outlines are somewhat oversize. Anchor unverified.
Coordinator: record too-big footprintProblem + additional footprints in
index.

## Stages

1 massing: 46 ft square body, hipped roof, four porches, chimneys, finial.
2 openings: per-elevation windows incl. ballroom row, sleeping/sun porch
glazing, doors. 3 materials/refinement: ashlar foundation, stringer
course, brackets, sandstone steps, porte cochere panels. Judged stage 3:
HELD, mean 2.6 (massing/materials 3.0, openings/features 2.5, footprint
2.0), largest discrepancy the oversize outline + absent carriage/storage
buildings.
5 fix round: modelled carriage house (cupola, dormers E/S/W/N, chimney,
twin-leaf entrance, garage door, bricked carriage/north entries) and
storage house on their candidates; lowered main hip (ridge 11.0 -> 9.9 m),
extended boxed eaves with off-white fascia and green molding, restricted
paired brackets to corners, shrank finial to photo scale; rebuilt east
porch as open portico (Tuscan pillars, side half-walls with stone caps,
corner piers, entrance sidelights/transom, five steps) below a sleeping
porch of paired screened windows over green panels; restored per-elevation
openings (ballroom rows E/S/W 4-5-4/N 3+4-light, south triple groupings
both floors + French doors onto the sun-porch roof, north triple stacked
windows above the porte cochere, west 2nd-storey sequence, keystones);
green arched porte-cochere panels on three sides with ashlar pier bases;
chimneys moved to documented positions as paneled brick with corbel band
and sandstone caps; foundation in reddish ashlar material, three-course
stepped-brick stringer. Pending independent re-judge; no new score
claimed.

## Regression / detail check (stage 5 vs stage 3)

Openings regular per elevation (east symmetry kept, triples evenly spaced,
ballroom rows aligned below cornice), no irregular/overlapping windows;
sun-porch 5S/3W counts unchanged. Silhouette: lower Prairie hip, finial
and four chimneys at documented positions, carriage cupola/dormers per
Section 7, no invented dormers on the main house. Complexity added only
where documented. Materials: tan brick, red shingle, forest-green
panels/molding, reddish ashlar foundation, pale stone trim/caps.

## Palette / heights

Light tan brick, red shingle roof, forest-green porch panels/molding,
reddish ashlar foundation, sandstone trim. Foundation 0.9 m, eave 8.6 m,
ridge 9.9 m, chimneys 10.55-10.75 m, carriage ridge 7.3 m / cupola
9.5 m, storage ridge 3.8 m.

## Gaps

Main outline oversize unresolved (too-big retained, anchor unverified);
carriage/storage outlines oversize vs documented plans (modelled at
documented dims centred in them); carriage dormer/cupola proportions and
main-house heights estimated from photos (no documented heights);
interior ballroom not modelled.

## Judge reviews

# 97001534 Mount View — Stage 3 Judge

Independent judge: I was not the sculptor. This is a separate critical review of the unchanged stage-3 candidate against the nomination and photographs. `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (`cmp` clean). Triangulated panel lines and bow-tie window shading in `render.png` were treated as render/panelisation artifacts, not geometry; `sculpt.py` was checked to confirm actual dimensions and placements.

Identity flag: complex-partial
footprintProblem: too-big

## Evidence summary

Section 7 (pp. 7–13) describes Mount View (Brooks-Yonkee House, 1911–12) as a Prairie School 2.5-storey light-tan brick house, approximately 46 ft square, on a reddish rock-faced ashlar foundation about 3 ft high, with a red asphalt hipped roof, extended boxed eaves, paired corner brackets, an iron finial, four corbelled paneled brick chimneys, decorative brickwork and ballroom windows below the cornice, and a porch on each side: east two-storey hipped porch 11.5×19 ft (open portico with Tuscan pillars below, enclosed sleeping porch above), south enclosed sun porch 14×19 ft, west enclosed entry porch 11×23 ft, and north flat-roofed porte cochere 14×17 ft on square brick piers with forest-green arched panels. The property also includes a 30×70 ft tan-brick carriage house to the west and a 19.5×11 ft storage/chicken house northwest. November 1996 photographs show the east front, entrance detail, northeast and southwest views: a low, wide-eaved hip roof, strong horizontal Prairie lines, and the recessed two-storey east porch. The README/sculpt record a named outline 2.9 m from the NRHP point but 505.4 m² / 25.9×20.2 m, oversize versus roughly 290 m² for documented body plus porches, with the model centred on an unverified anchor and the carriage/storage buildings unmodelled.

## Scores

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.6 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.6 is below 3.5; Openings, Features and Footprint are below 3; footprint fit 2.0 is below the required 3. An oversize outline with substantial unmodelled complex resources cannot be passed on the main house's appearance. It still ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest discrepancy

The footprint does not fit the documented house: the 505 m² outline is roughly three-quarters larger again than the approximately 290 m² body-plus-porches plan, so the correctly-sized model merely floats centred inside an oversize rectangle on an unverified anchor, while the 30×70 ft carriage house and storage building that complete the property are absent. Placement on the map is therefore not established by this outline.

## Other discrepancies

- The main roof is too steep and pyramidal (8.6 m eave to 11.0 m ridge over a 14 m square, with a small cone finial); the photographs show a much lower Prairie hip with very extended boxed eaves, off-white soffits, green molding and paired brackets at corners only. The model instead runs brackets around every elevation.
- The east two-storey porch does not read as documented: the sleeping porch is one huge dark screen over a solid forest-green band, the open portico below is blocked by a half-wall and corner piers, and the Tuscan stone pillars, brick half-walls with stone caps, entrance transom/sidelights and five sandstone steps are not convincingly reproduced.
- Openings are regularised and incomplete: ballroom windows are reduced to two per side rather than the documented per-elevation patterns; the south triple-window groupings, French doors onto the sun-porch roof, north triple stacked windows above the porte cochere, decorative brick surrounds/keystones and sandstone sills are missing or token.
- South sun porch, west entry porch and north porte cochere are present as masses, but their window counts, green arched panels, pier bases and roof forms are simplified; the porte cochere in particular reads as a dark slab on two piers rather than a flat-roofed structure with arches on three sides.
- Chimneys are plain tan blocks in wall material, not corbelled paneled brick with sandstone caps, and their positions/heights are asserted.
- Materials are broadly tan brick, red roof and green accents, but the foundation is pale trim rather than reddish rock-faced ashlar, the stringer course is a pale band rather than stepped brick, and brick texture/colour is uniform across house and chimneys.

## Fixes

1. Resolve the oversize outline: derive the house-plus-porches footprint from documented dimensions and verified position, or keep footprint fit below 3 and the HELD verdict; do not centre a correct plan in a wrong rectangle and call it a fit.
2. Model the carriage house and storage/chicken house as separate resources, or retain the complex-partial flag with honest quality scores.
3. Lower the main hip roof, extend boxed eaves with correct soffit/molding, restrict paired brackets to corners, and scale the iron finial from the photographs.
4. Rebuild the east porch as an open portico with Tuscan pillars and half-walls below an enclosed sleeping porch with paired screened windows over green paneling; correct the other three porches' openings, arches and piers.
5. Restore per-elevation window patterns including ballroom rows, south triples/French doors and north stacked triples, with brick surrounds, keystones and sandstone sills; make chimneys paneled brick with sandstone caps and the foundation reddish ashlar.

## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. I
re-read the README evidence (Section 7 pp. 7–13, Nov 1996 Photos),
the stage-3 judge above, `sculpt.py` and `render.png`
(panelisation/bow-tie shading treated as render artifacts, not
geometry). `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`79b8ba6731a62f1acb3d8bbd8f7662f1e5ff70b40b2c8ddf99b410119d63fb6c`
for both), so the stage-5 candidate is what was judged. Cached
evidence was sufficient; no NPS fetch was needed.

Identity: multi-footprint complex — main house on named outline
e301be6e-67c2-4e03-81d2-3c093e21fb65 plus carriage house on
2b6fd843-2232-4c71-b038-45b28033243c and storage/chicken house on
930e3daa-02ce-4f47-a9b9-7a4ee1b2b265, so complex-partial is
resolved in coverage; the anchor remains unverified.

footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: fails. Mean 3.1 is below 3.5 and footprint
2.0 is below the required 3. The house, carriage house and
storage house now read convincingly, but appearance cannot pass
a property whose placement is not established by its outlines.
It still ships under ship-everything/honest-quality rules with
this verdict recorded, improved from the stage-3 mean of 2.6.

## Largest remaining discrepancy

The main outline still does not fit the documented house:
e301be6e is 25.9 × 20.2 m / 505.4 m² against roughly 290 m² for
the 46 ft-square body plus its four porches — about three-quarters
larger again — so the correctly-sized documented plan merely sits
centred on the unverified anchor inside an oversize rectangle, and
its position and orientation on the map are not established by
this outline. The secondary buildings repeat the same problem at
smaller scale: the carriage house is modelled at its documented
30 × 70 ft (≈195 m²) centred in a 248.0 m² outline, and the
storage house at 19.5 × 11 ft (≈20 m²) centred in a 27.6 m²
outline, so their placement is likewise asserted by centring
rather than evidenced by fit. Nothing in the stage-5 round
resolves this; too-big is correctly retained.

Improved/regressed per stage-3 fix:

1. Oversize outline: not improved — the 505 m² main outline,
   centred plan and unverified anchor are unchanged, and the two
   added secondary outlines are also oversize versus their
   documented plans. This fix remains open and alone blocks a
   pass.
2. Carriage/storage houses: greatly improved — both are modelled
   at documented dimensions in their documented relative
   positions (carriage house west, storage house north of it /
   northwest of the house), the carriage house with central
   cupola, hipped dormers, south-end chimney, twin-leaf entrance,
   garage door and bricked carriage/north entries, the storage
   house with south door flanked by windows, two north windows
   and no east/west openings; dormer/cupola proportions are
   photo estimates and the carriage lightning-rod cone is not in
   the cited evidence summary.
3. Roof/eaves/brackets/finial: improved — the hip is lowered
   (ridge 11.0 → 9.9 m), boxed eaves are extended with off-white
   fascia and green molding, paired brackets are restricted to
   the corners and the finial is shrunk to photo scale; the
   1.0–1.1 m eave projection and the solid red hip still dominate
   the render, and main-house heights remain photo-estimated.
4. Porches: improved — the east porch is now an open portico
   (Tuscan pillars, side half-walls with stone caps, corner
   piers, entrance sidelights/transom, five steps) below a
   sleeping porch of paired screened windows over green panels,
   and the porte cochere has green arched panels on three sides
   with ashlar pier bases; the sleeping-porch green band is still
   a solid slab, the pillars are token, and the porte-cochere
   arches are accent-on-accent and barely legible.
5. Openings/chimneys/foundation: improved — per-elevation
   patterns are restored (ballroom rows E/S/W 4-5-4 and N 3+4
   lights, south triple groupings on both floors, French doors
   onto the sun-porch roof, north triple stacked windows above
   the porte cochere, west second-storey sequence), chimneys sit
   at documented positions with corbel band and sandstone caps,
   and the foundation/stringer are present; keystones are token
   cubes, the chimney corbel band and the ashlar foundation both
   use the red roof material (conflating ashlar with shingle),
   and the stepped-brick stringer is wall-on-wall and invisible.

Regression/detail check: openings stayed regular per elevation
(east symmetry kept, triples evenly spaced, ballroom rows aligned
below the cornice, sun-porch 5S/3W counts unchanged; no irregular
or overlapping windows) and no dormers were invented on the main
house; the lower Prairie hip, finial, four chimneys and carriage
cupola/dormers follow Section 7/photos. Silhouette/detail errors
remaining are the over-dominant red roofs, the solid green
sleeping-porch band, illegible porte-cochere arches and the
unverified carriage lightning rod; complexity was otherwise added
only where documented.

Next fixes:

1. Resolve the footprint: derive a verified house-plus-porches
   outline and anchor from documented dimensions and position
   evidence, or keep footprint below 3 and the HELD verdict;
   likewise verify carriage/storage placement instead of centring
   documented plans in oversize outlines.
2. Separate materials: reddish ashlar foundation, stepped-brick
   stringer and paneled/corbelled chimney brick must not share
   the red roof or plain wall material; give keystones/sills
   legible scale.
3. Make the porte-cochere arches and sleeping-porch paneling
   legible (contrast, not accent-on-accent or a solid band), and
   check the eave projection and roof heights against the
   photographs.
4. Evidence or remove the carriage lightning rod, and firm up
   carriage dormer/cupola proportions from the photographs.
