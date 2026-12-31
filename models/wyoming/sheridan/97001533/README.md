---
nrhp_ref: '97001533'
name: Sheridan Flouring Mills, Inc.
state: wyoming
county: Sheridan
city: Sheridan
address: 2161 Coffeen Ave.
gers_id: 7293eebd-94a9-4001-9a1a-1c0cf8bc1e61
status: held
lon: -106.94174194
lat: 44.774182790000005
eave_height_m: 18.3
total_height_m: 48.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001533
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; elevator/tanks/stack plan reconstructed inside merged
    rectangle (judge: merged-footprint, mapped to wrong-shape); tank grid inferred,
    west candidate excluded by Firestone inference'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.94174194
  lat: 44.774182790000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b000000baae4e8443bc5ac0302306cb22634640acaf09c446bc5ac0302306cb22634640292d12c946bc5ac060c77f8120634640881ba66c47bc5ac02539059e206346403b39437147bc5ac07cc509021a634640dc92663d46bc5ac0b8fd971018634640530b804c46bc5ac0e217a8d60c634640607df26643bc5ac0ac600ac50c63464007639f5b43bc5ac0ce10d8e610634640e98e0fc443bc5ac0e04db7ec10634640baae4e8443bc5ac0302306cb22634640
  bbox:
  - -106.9418605
  - 44.7738272
  - -106.9416112
  - 44.7744993
publishable: false
gers_ids:
- 7293eebd-94a9-4001-9a1a-1c0cf8bc1e61
- 905a6c60-adf5-4b83-857a-c7de6ae57636
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; elevator/tanks/stack plan reconstructed inside merged rectangle
  (judge: merged-footprint, mapped to wrong-shape); tank grid inferred, west candidate
  excluded by Firestone inference'
---

# 97001533 - Sheridan Flouring Mills, Inc.

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone script builds stage 5 exactly). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement, judged), `stage-5.gltf` (fix round);
candidate hash = stage-5 hash (verified). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here.
Status: **HELD (stage 3, mean 2.4) — stage 5 PENDING-REJUDGE**.

## Evidence

Section 7 pp.8-14 read; 1997 Photos viewed (aerials, silos, east entrance,
sign). 1920-21 reinforced-concrete mill (Mill Inn from 1978): north
two-storey brick boiler house 49x48 ft with flat-roofed monitor (seven
bricked bays) on its west roof slope and partially-above-grade basement,
central six-storey tower 35x52 ft / 63 ft, south two-storey wing
110x35 ft / 23 ft, 1943 addition 41x42 ft extending east plus 7x16 ft
one-storey west brick addition, girder bays (tower 4/floor E&W, wing
5 E&W) with fluted-block/wood-lap infill, horizontal sliding windows and
louvered ventilators, 7 ft balcony + loading-dock slabs E&W, dark metal
mansard canopies, west glass elevator shaft (2nd bay from north) with roof
penthouse, west enclosed entry, east lobby canopy, north fire escape,
gently sloping concrete gable roofs, south-end second-storey addition bays
bricked over. North across a narrow gap: elliptical grain elevator
40x50 ft / 144 ft, fourteen 30 ft-diameter / 110 ft storage tanks in seven
pairs, circular smokestack at the elevator's southeast side extending
above it, covered conveyor to the mill, east unloading shed, south
"Best Out West" sign.

## Match decision / footprintProblem

Mill: chosen 7293eebd (1125.9 m2, v2, named 'Mill Inn',
point-in-footprint, score 90); 74.3 m NS span matches summed component
lengths. Elevator/tanks/smokestack now modelled on merged candidate
905a6c60-adf5-4b83-857a-c7de6ae57636 (v1, 857.1 m2, u -8.0..7.4,
v 40.6..97.3 from the mill anchor), embedded in `FOOTPRINTS`: its 15.4 m
width is the elevator's documented 50 ft EW dimension, and the fourteen
30 ft tanks fit as seven interlocking pairs (centres 6.3 m EW x 5.9 m NS)
exactly filling the outline north of the elevator at its south end — a
defensible reconstruction from documented dimensions + outline, not
invented placement. The other northern candidate 38e5ccdd (u -34.5..-13.6,
west of the tanks) is NOT modelled: Section 10 places an excluded modern
Firestone building directly west of the elevator/tanks, which that outline
is taken to be (inference, flagged). footprintProblem: one-of-several
(partly resolved — principal resources now modelled, but on a merged
rectangular outline, so tank/elevator plan is reconstructed within it);
mill west outline bulge to x=-9.4 m remains wider than balcony/entry
(modelled to x=-5.6 m). Anchor unverified. Coordinator: record
footprintProblem/additional footprint 905a6c60 in index.

## Stages

1 massing: boiler house+monitor, tower+penthouse, south wing, 1943
addition, balcony slabs, west entry. 2 openings: tower/wing girder-bay
windows, boiler windows, monitor bricked bays, glass elevator shaft.
3 materials/refinement: mansard canopy bands, balcony rails, brick girder
accents, exterior stairs, brackets. Judged stage 3: HELD, mean 2.4
(massing/openings/features/materials 2.5, footprint 2.0), largest
discrepancy the unmodelled elevator/tanks/smokestack.
5 fix round: modelled elliptical 144 ft elevator, fourteen 110 ft tanks
(seven pairs) with top gallery, SE smokestack (48.0 m), conveyor, east
shed and south sign panel (no lettering) on footprint 905a6c60; flattened
all component roofs to gently sloping concrete decks (tower eave 18.3 m /
ridge 19.2 m); rebuilt mansard canopies as thinner dark-metal bands below
the eaves plus entry/lobby canopies (red bands removed, brick accents
desaturated); rebuilt tower/wing/addition elevations as girder bays with
fluted-block (tower 3-6) / wood-lap infill panels, larger horizontal
sliding windows, louvered ventilators and motel-unit doors; bricked over
the south-end second-storey addition bays; corrected boiler house
(exposed basement band + basement windows/door north, seven north sliding
windows, three east + entrance stair, two west + three bricked units) and
monitor (west roof slope, sloped east side, seven bricked bays on west
face); added 1943 west addition and east wood deck, balcony brackets and
loading-dock slabs, north fire-escape platforms/rails, glass-shaft
glazing bands and penthouse over the shaft. Pending independent re-judge;
no new score claimed.

## Regression / detail check (stage 5 vs stage 3)

Openings kept regular: tower 4 bays x 6 floors, wing 5 x 2, addition 2 x 2
E&W at even spacing, no irregular/overlapping windows introduced; panel
slabs are uniform per bay. Silhouette: elevator/tanks/stack now present at
documented heights; no dormers/chimneys invented on the mill; penthouse,
monitor and fire escape per Section 7/photos. Complexity added only where
documented (conveyor, shed, sign panel without lettering, gallery).
Materials separated as far as the four-material palette allows: off-white
painted brick/concrete, pale fluted-block panels, muted salvaged-brick
infill/piers, dark concrete/tar roofs and canopies, dark glazing.

## Palette / heights

Off-white painted brick/concrete frame, dark concrete/tar roof, muted
red-brick accents, dark glazing. Tower eave 18.3 m ridge 19.2 m, boiler
eave 8.4 m, wing ridge 7.0 m, elevator 43.9 m, tanks 33.5 m, smokestack
48.0 m.

## Gaps

Tank/elevator plan reconstructed within a merged rectangular outline
(individual bin outlines not in Overture); smokestack diameter/height and
east shed size estimated from photos; signage lettering, conveyor exact
alignment and interior motel conversion not modelled; west mill outline
bulge and anchor unverified; candidate 38e5ccdd identification as the
excluded Firestone building is an inference.

## Judge reviews

# 97001533 Sheridan Flouring Mills, Inc. — Stage 3 Judge

Independent judge: I was not the sculptor. This is a separate critical review of the unchanged stage-3 candidate against the nomination and photographs. `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (`cmp` clean). Triangulated panel lines in `render.png` were treated as render/panelisation artifacts, not geometry; `sculpt.py` was checked to confirm actual dimensions and placements.

Identity flag: complex-partial
footprintProblem: one-of-several

## Evidence summary

Section 7 (pp. 8–14) describes the 1920–21 reinforced-concrete flour mill (Mill Inn from 1978) as an elongated north–south building: a two-storey brick boiler house 49×48 ft with monitor at the north, a central six-storey tower 35×52 ft and 63 ft high, a two-storey south wing 110×35 ft and 23 ft high, and a 1943 two-storey addition 41×42 ft extending east. It details concrete girder bays (tower four per floor east/west, wing five east/west), a 7 ft concrete balcony between floors east and west, metal mansard canopies, a west glass elevator shaft and enclosed entry, and gently sloping concrete gable roofs. Crucially, the same property includes the separate 144 ft elliptical grain elevator, 110 ft storage tanks and circular smokestack to the north — described as dominating the skyline with the mill. The 1997 photographs are dominated by those silos/elevator, with aerials, the east entrance and the "Best Out West" sign. The README/sculpt record a named 1,125.9 m² mill outline whose 74.3 m north–south span matches summed component lengths, a west outline bulge wider than balcony/entry, an unverified anchor, and the elevator/tanks/smokestack unmodelled on separate footprints.

## Scores

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 2.0 |
| Mean | 2.4 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.4 is below 3.5; every category is below 3; footprint fit 2.0 is below the required 3. The unmodelled grain elevator, tanks and smokestack are principal resources, not minor outbuildings, so the mill component's appearance cannot pass the property. It still ships under ship-everything/honest-quality rules with this verdict recorded.

## Largest discrepancy

The tallest and most recognisable part of the nominated property is missing: the 144 ft grain elevator, fourteen 110 ft storage tanks and smokestack that dominate every photograph and the Section 7 description are not modelled at all. What ships is only the lower mill/Mill Inn component, so the silhouette by which the property is identified is absent.

## Other discrepancies

- Roofs are modelled as prominent dark pitched gables on boiler house, tower, south wing and 1943 addition; Section 7 and the photographs indicate gently sloping concrete roofs largely read as flat/parapeted, with metal mansard canopies below the eaves. The red-brown canopy bands in the render are too high, too solid and the wrong material reading, with no signage.
- Girder-bay articulation is weak: tower and wing windows are small dark squares punched in a uniform brick-textured wall, rather than large concrete-framed bays filled with fluted block, wood lap siding, horizontal sliding windows and louvered ventilators as described for the motel conversion. Red brick pier accents are applied only to the wing and are too saturated.
- The boiler-house monitor is a centred box with bricked bays on its west face; Section 7 places a flat-roofed monitor with seven bricked-over bays on the west roof slope, with a sloped east side, after two original monitors were joined. Boiler-house window counts/positions are regularised inventions, and the partially-above-grade basement giving a three-storey north reading is not shown.
- South-end second-storey bays of the 1943 addition are documented as bricked over, but are modelled glazed; the west enclosed entry, glass elevator shaft, east lobby canopy, fire escape, conveyor connection and exterior stairs are absent, token, or misplaced.
- Balcony slabs and rails run the full length as thin pale strips without concrete brackets, loading-dock slab, or the documented distinction between balcony, canopy and dock levels.
- Materials are flattened: off-white painted brick/concrete frame, cement block, wood siding and tar-and-gravel roofs all collapse into beige brick texture, dark roof planes and red accents.

## Fixes

1. Model the principal northern resources — elliptical 144 ft elevator, 110 ft tanks and smokestack, with the narrow gap and conveyor relationship to the mill — on their own footprints, or keep the complex-partial flag, footprint score below 3, and HELD verdict.
2. Flatten the component roofs to gently sloping concrete decks and rebuild the metal mansard canopies at the correct level on tower, wing, addition and entries.
3. Rebuild elevations as concrete girder bays with the documented infill materials and horizontal sliding windows; correct the bricked-over south bays and boiler-house/monitor arrangement, including the exposed basement at the north.
4. Add or correct the west glass elevator shaft and enclosed entry, east entrance canopy, fire escape, balcony brackets/rails and loading-dock slabs from Section 7.
5. Separate painted brick, concrete frame, fluted block, wood siding and roof materials; remove the over-saturated red pier/canopy treatment.

## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. I
re-read the README evidence (Section 7 pp. 8–14, 1997 Photos), the
stage-3 judge above, `sculpt.py` and `render.png` (panelisation lines
treated as render artifacts, not geometry). `candidate.gltf` is
byte-identical to `rounds/stage-5.gltf` (sha256
`72e4e9fd2609494fc0ead5845d9533a3d09ff937a840e1bb8a60af2ea27bcedd`
for both), so the stage-5 candidate is what was judged. Cached
evidence was sufficient; no NPS fetch was needed.

Identity: multi-footprint complex — mill on named outline
7293eebd-94a9-4001-9a1a-1c0cf8bc1e61 plus elevator/tanks/smokestack
on merged northern outline 905a6c60-adf5-4b83-857a-c7de6ae57636;
complex-partial is resolved in coverage, but the west candidate
38e5ccdd is excluded only by the flagged inference that it is the
excluded modern Firestone building west of the tanks, and the
anchor remains unverified.

footprintProblem: merged-footprint

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: fails. Mean 3.1 is below 3.5 and footprint
2.5 is below the required 3, although no category is below 2.5 and
the stage-3 mean of 2.4 is substantially improved. It still ships
under ship-everything/honest-quality rules with this verdict
recorded.

## Largest remaining discrepancy

The northern resources are now present at documented heights, but
their plan is a reconstruction inside a merged rectangle, not
evidenced placement. The envelope is defensible: the 905a6c60
outline is 15.4 m wide against the elevator's documented 50 ft
(15.24 m) east–west dimension, sits north of the mill across the
documented narrow gap, and its length can accommodate the
elevator plus tanks. Inside it, however, the arrangement is
inferred by construction: the fourteen 30 ft (9.14 m) tanks are
placed as two columns by seven rows with centres only 6.3 m
east–west and 5.9 m north–south apart — spacing chosen so the
outer span exactly fills the rectangle, which forces each cylinder
to overlap its neighbours by roughly 3 m. In the render the tanks
therefore read as one corrugated slab in which fourteen individual
bins cannot be counted from the side, and nothing in the cited
evidence independently confirms a 2×7 grid, the top gallery's
extent, or those centre spacings. Elevator-at-the-south-end is
better supported (south sign, conveyor to the mill, stack at its
southeast side), but the smokestack diameter/height and the east
unloading shed's size are photo estimates, the stack (to u = 8.15 m)
and shed (to u = 10.4 m) protrude east of the 905a6c60 outline
(east edge u ≈ 7.4 m), the northernmost tanks overshoot the
outline by ~0.2 m, and the mill's west outline bulge (to
x = −9.4 m) still exceeds the modelled balcony/entry (to
x = −5.6 m). The flat south sign panel also floats in front of the
elevator's curved elliptical face at its edges and carries no
"Best Out West" lettering. Rooting is therefore envelope-level,
not plan-level, which caps Footprint below 3.

Improved/regressed per stage-3 fix:

1. Northern elevator/tanks/smokestack: greatly improved — the
   skyline-dominating 144 ft elevator, fourteen 110 ft tanks,
   stack above the elevator, conveyor, east shed and sign panel
   are all modelled; regressed only in that the inferred tank
   grid, floating sign panel and outline-protruding shed/stack
   are new defects the stage-3 model did not have.
2. Roofs/canopies: improved — component roofs are now gently
   sloping decks (tower eave 18.3 m, ridge 19.2 m) and the
   over-saturated red bands are thinner dark-metal mansard
   canopies below the eaves plus entry/lobby canopies; the dark
   roof decks still read as heavy slabs over the wing/addition.
3. Girder bays/boiler house/monitor: improved — tower 4 bays ×
   6 floors and wing 5 × 2 with fluted-block/wood-lap infill
   panels, horizontal sliding windows, louvered ventilators,
   bricked-over south-end second-storey bays, exposed basement
   band, corrected boiler window counts and the monitor on the
   west roof slope with seven bricked bays; panels and
   motel-unit doors are still uniform repetitions, and the
   monitor remains a plain box.
4. Shaft/entry/canopy/fire escape/balcony: improved — west glass
   shaft in the 2nd bay from north with penthouse, enclosed
   entry, east lobby canopy, fire-escape platforms/rails,
   balcony brackets and loading-dock slabs are present; the
   shaft reads as a dark slab with trim bands rather than
   glazing, and the fire escape is token platforms plus a ladder
   upright.
5. Materials: improved — red accents desaturated, off-white
   painted brick/concrete, pale panels, muted brick infill and
   dark roofs/canopies are separated as far as the palette
   allows; fluted block, wood lap, concrete frame and
   tar-and-gravel still collapse into trim/accent/roof, and the
   concrete elevator/tanks share the mill's brick-textured wall
   material.

Regression/detail check: openings stayed regular (tower 4 × 6,
wing 5 × 2, addition 2 × 2 at even spacing; no irregular or
overlapping windows introduced) and no dormers or chimneys were
invented on the mill; penthouse, monitor and fire escape follow
Section 7/photos. Against that, the elevator's three regular
tiers of windows are not documented in the README evidence
summary, the tank overlap is a silhouette/detail error (fourteen
bins not legible as fourteen), and the floating unlettered sign
panel is a new silhouette defect. Complexity was otherwise added
only where documented (conveyor, shed, gallery, brackets, rails).

Next fixes:

1. Verify the tank/elevator plan from the nomination aerials or
   other imagery (not Overpass): confirm or correct the 2×7 grid
   and centre spacings, gallery extent, stack position/diameter
   and shed size, and pull the stack/shed inside evidenced
   footprints or document their outlines.
2. Verify the identity/date of west candidate 38e5ccdd before
   relying on its exclusion as the modern Firestone building, and
   verify the anchor; reconcile the mill west outline bulge.
3. Seat the sign panel on the elevator's curved face and add
   "Best Out West" lettering or an honest blank-panel note;
   evidence or remove the elevator window tiers.
4. Separate concrete, fluted-block, wood-lap and tar-roof
   materials (no brick texture on the concrete tanks/elevator)
   and make the glass shaft read as glazing.
