---
nrhp_ref: '83003359'
name: Cooper Mansion
state: wyoming
county: Albany
city: Laramie
address: 1411 Grand Ave.
gers_id: 8524e148-51a2-427a-a55c-f02ab0a93416
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: named 'Cooper House' footprint 8524e148-51a2-427a-a55c-f02ab0a93416
  v2 (OpenStreetMap + Microsoft ML Buildings, height 6.32 m, 311.8 m2, NRHP point
  36.0 m east) spans 24.0x16.4 m against the documented C-plan 64 ft N/S sides x 46
  ft E/W sides (19.5x14.0 m); named 'Cooper Carriage House' 4f4fb37e-7fdb-4984-b316-c926156c385a
  v1 north is the 1923 squash court-garage, second contributing building
lon: -105.578244325
lat: 41.3104942
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003359
sculpt: sculpt.py
anchor:
  lon: -105.578244325
  lat: 41.3104942
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 0103000000010000001100000011efef2202655ac07ae5d594bfa74440b7442e3803655ac0455c4aa7bfa744405220fd4003655ac039b4c876bea7444099fad40c04655ac0f2ed5d83bea744401c94d51904655ac04091ddbbbca74440d5b9fd4d03655ac0f39771aebca74440c393275a03655ac0aca92c0abba74440129c9f87ff645ac0128942cbbaa744403ced3a65ff645ac0c8b02f7ebfa74440ee91729c00655ac0bca65192bfa744404190cd9f00655ac06f23af18bfa74440b21a01cb00655ac02d62331bbfa7444006195cce00655ac08de0359ebea744408822eefb01655ac0ec1681b1bea74440352493f801655ac0a4da4c2abfa744409a8ddf2502655ac0f7d8a72dbfa7444011efef2202655ac07ae5d594bfa74440
  bbox:
  - -105.5783753
  - 41.310388
  - -105.5780881
  - 41.3105363
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
gers_ids:
- 8524e148-51a2-427a-a55c-f02ab0a93416
- 4f4fb37e-7fdb-4984-b316-c926156c385a
---

# 83003359 - Cooper Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified, sha256 d6d8b23a7c6789fab583ae846a7dc291c693f232980844dd2b60f381fd2f07af). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and visually compared with the nomination front/east/west/garage photos; roof caps corrected from trim to stucco after first render. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage 5 below), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and addendum read, photos viewed (front looking north with towers flanking recessed arched centre and columned arbor; east side/rear with vine lattices and tile shed roofs; west porte-cochere; squash court-garage with gable, balcony, exterior stair, garage doors). 1921 Wilbur Hitchcock Mission/Pueblo mansion, stark white stucco over brick, two levels atop tall foundation, C-shaped plan 64 ft on north/south sides by 46 ft on east/west sides, east/west tower-like projections flanking a central open space with brick patio and massive arbor on four fat Tuscan columns, similar arbor over west porte-cochere main entrance, flat main roof with red clay tile shed/apron roofs over windows and arched openings, multipaned windows with red brick sills, cypress vine lattices, south second-level three-arched porch with bell, north first-level arcade. The 1923 squash court-garage is a 1.5-story stuccoed brick building with clay-tile gable roof, south staircase/balcony, two garage openings, blue shutters.

## Match decision / footprintProblem evidence

Named "Cooper House" footprint `8524e148-51a2-427a-a55c-f02ab0a93416` v2 (OpenStreetMap + Microsoft ML Buildings, height 6.32 m; NRHP point 36.0 m east) is the mansion at 1411 Grand Ave., and named "Cooper Carriage House" `4f4fb37e-7fdb-4984-b316-c926156c385a` v1 to the north is the squash court-garage (second contributing building, modelled at its true offset). The mansion outline spans 24.0x16.4 m against the documented 19.5x14.0 m plan, absorbing porte-cochere, arbor and patio projections, hence footprintProblem: `too-big` (single value). The model subdivides the outline to the documented plan with towers, recessed centre, arbor and porte-cochere inside it. Anchor is the mansion footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: west/east towers and recessed centre with flat parapet roofs, south arbor on Tuscan columns, west porte-cochere, squash court-garage north with tile gable/shed roofs. 2 Openings/features: tower multipane windows both floors, centre French doors, three south arches with bell, east/west/north windows and arcade arches, west arched entrance, chimney; garage doors, balcony, exterior stair and windows. 3 Materials: red tile shed roofs over south/east windows and centre arches, tile parapet caps, viga ends, arbor beam ends, vine lattices, brick sills, foundation band.

## Palette / heights

White stucco, red clay tile, dark sash/beams. Heights photo-estimated: centre parapet 8.6 m, towers 9.3/9.6 m, chimney 10.2 m (Overture height 6.32 m reads low for two levels on a tall foundation).

## Gaps / unmodelled

Exact C-indent depths, carved beam ends, interior granite vestibule/parquet and squash court out of scope (lattice grid and blue shutters added at stage 5; shutters use the dark accent material, the palette's only blue-grey); garage fenestration regularised from its south photo. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix round (2026-12-30, pending re-judge)

Judge HELD 3.20 fixes, hand-edited in `sculpt.py` behind `stage>=5`
(stages 1-3 regenerated byte-identical; `candidate.gltf` ==
`rounds/stage-5.gltf`, cmp-verified, sha256 above; both FOOTPRINTS and
the mansion footprint-ring vertex-mean anchor unchanged, garage offset
GX,GY unchanged): (1) tile shed roofs selective — continuous shed over
each tower's upper south windows, lower shed only on the east tower,
centre-arch shed kept, east sheds only over the paired lower windows
and arched door; identical per-window awnings removed; east
fenestration reset to photo 3 (tall upper south, paired upper north,
paired lower, arched door); (2) garage south rebuilt per photo 2: two
panelled garage doors under the west shed slope, balcony on posts with
rail under the east gable, exterior stair descending westward along
the facade, blue (accent) shutters at upper windows and balcony door —
outward normals now taken about the garage centre so its openings face
south (`render-garage.png` SE view; a true south view is occluded by
the mansion, as on site); (3) tower-pair east shift documented, not
moved: the too-big outline spans x -11.0..13.1, the porte-cochere
occupies its west strip (x -11.0..-6.4) and the east tower is flush
with the outline's east side, so the documented 19.5 m tower pair
(x -6.5..12.5) necessarily sits east of the outline centre; arbor
(y to -11.15) and porte-cochere (x to -11.0) stay inside the envelope;
(4) lattice slabs replaced by open grid patterning east/west, flat
roof planes recessed inside the tile parapet caps with a shadow border,
north viga ends added; (5) front-looking-north view rendered
(`render-front.png`, photo 6: arbor, three arches and bell centre
visible) plus SE `render.png`. Status: **PENDING RE-JUDGE**,
publishable false. JUDGE.md untouched.

## Judge reviews

# Judge review — 83003359 Cooper Mansion (stage 3)

Independent judge (did not sculpt this model), 2026-12-30. Very critical
pass against nomination Section 7/addendum and photos (NPS cache sheet
viewed: front looking north, garage looking north, east/rear, west
porte-cochere, front NW), README, sculpt.py and render.png (SE view).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing another fix
round, not withheld. Judge touched only this JUDGE.md; sculpt.py/README
not edited.

## Scores (0-5)

| Massing | Openings | Features | Materials | Footprint | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.0 | 3.5 | 3.0 | **3.20** | **HELD** |

## Evidence / identity / footprintProblem

Evidence: 1921 Wilbur Hitchcock Mission/Pueblo mansion, white stucco
over brick, two levels on a tall foundation, C-plan 64x46 ft
(19.5x14.0 m), east/west tower-like projections flanking a recessed
centre with brick patio and arbor on four fat Tuscan columns, west
porte-cochere main entrance, flat roof with red clay tile shed/apron
roofs, multipaned windows with brick sills, vine lattices, south
three-arched second-level porch with bell, north arcade; 1923 squash
court-garage, 1.5-story stuccoed brick, clay-tile gable, south
balcony/exterior stair, two garage openings, blue shutters.

Identity: FIRM for both buildings. Named "Cooper House" 8524e148 at
1411 Grand Ave. and named "Cooper Carriage House" 4f4fb37e north (the
squash court-garage, second contributing building). footprintProblem =
`too-big`: the mansion outline (24.0x16.4 m) exceeds the documented
19.5x14.0 m plan, absorbing porte-cochere/arbor/patio. The model
subdivides it correctly in principle (towers x -6.5..12.5, recessed
centre, arbor, porte-cochere west), but the finished span is
25.6 m wide and the tower pair sits east-shifted inside the outline, so
footprint fit is 3.0. Garage offset verified against its outline
coordinates: centre ~5.5 m west and ~37 m north of the mansion anchor,
matching GX,GY = (-5.7, 37.3) — true offset, correctly modelled, not
invented. Anchor is the mansion footprint ring vertex-mean (verified
false); NRHP point 36 m east rightly not used.

Candidate verification: candidate.gltf == rounds/stage-3.gltf,
byte-identical (cmp clean), sha256
73aff51812e0aef64c9964ac55e5b41cda1b76602dd140fbcd29a83ff85f52ed.
Model span 25.6 x 55.3 m (includes garage), height 10.2 m.

## Largest remaining discrepancy

The mansion massing is right but the surfaces are over-regularised:
identical red tile awnings over nearly every south/east window, flat
cream roof slabs, and lattice slabs read as applied pattern rather than
the photographed stucco mass with selective tile shed roofs, viga ends
and vine lattices. The squash court-garage, though correctly placed,
is the weakest volume — from the render its south balcony/stair and
garage doors barely read, and its gable/shed split is cruder than
photo 2.

## Regression / detail check

Stage 3 adds tile shed roofs, parapet caps, viga/arbor beam ends,
lattices, brick sills and foundation band; roof caps corrected to
stucco after first render, no regression. Three south arches with bell,
French doors, north arcade and west arched entrance are present in
code. Blue garage shutters and exact C-indent depths are documented
omissions. Window rhythm is regular to a fault — counts on the east
elevation exceed what the east/rear photo shows.

## Specific fixes for next round

1. Make tile shed roofs selective (centre arches and photographed
   windows only), vary/remove the identical per-window awnings, and
   check east-elevation window count against the east/rear photo.
2. Garage: make south garage doors, balcony rail and exterior stair
   legible from a south render matching photo 2; add blue shutters.
3. Centre the tower pair/recessed centre within the too-big outline or
   document the east shift against the outline; keep porte-cochere and
   arbor inside the 24.0 m envelope.
4. Soften lattice slabs into lattice patterning and break up the flat
   cream roof planes (parapet shadow/tile cap already present — make
   them read).
5. Render front-looking-north (photo 6) and garage-south views for
   re-judge; SE view alone cannot verify the arbor/bell centre.

## Re-judge stage 5 — 2026-12-31

Independent re-judge (did not sculpt). Audit first: `candidate.gltf` ==
`rounds/stage-5.gltf`, byte-identical (md5
3393f5bca62088ded686af7f19e7fa3f; sha256
d6d8b23a7c6789fab583ae846a7dc291c693f232980844dd2b60f381fd2f07af,
matching README). Fix present in code and renders (front/garage views
supplied); span 25.3 x 55.2 m including garage, height 10.2 m. Pass
bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing another
fix round, not withheld. Judge touched only this JUDGE.md.

| Massing | Openings | Features | Materials | Footprint | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.5 | 3.0 | **3.30** | **HELD** |

Evidence / identity: 1921 Wilbur Hitchcock Mission/Pueblo mansion,
white stucco over brick, two levels on tall foundation, C-plan 64x46 ft
(19.5x14.0 m), east/west towers flanking recessed centre with patio
and arbor on four fat Tuscan columns, west porte-cochere entrance,
flat roof with selective red clay tile shed roofs, multipaned windows
with brick sills, vine lattices, south three-arched porch with bell,
north arcade; 1923 squash court-garage, 1.5-story stuccoed brick,
clay-tile gable, south balcony/exterior stair, two garage openings,
blue shutters. Identity FIRM for both buildings: named "Cooper House"
8524e148 at 1411 Grand Ave. and named "Cooper Carriage House"
4f4fb37e north at its true offset. footprintProblem is the single
allowed value `too-big`: the mansion outline (24.0x16.4 m) exceeds
the documented plan, absorbing porte-cochere/arbor/patio. Anchor is
the mansion footprint-ring vertex-mean, never the NRHP point.

Stage-5 check: tile sheds are now selective (continuous over tower
upper south windows, lower shed east tower only, centre-arch shed,
east sheds only over paired lower windows/arched door) and east
fenestration matches the reset rhythm; front view shows arbor, three
arches and recessed centre; lattice is open grid, roof planes
recessed in parapet caps, north viga ends added; tower-pair east
shift is documented against the outline rather than hidden.

Largest remaining discrepancy: the squash court-garage still barely
reads — in `render-garage.png` its balcony/stair are small dark
marks and the two garage doors and blue shutters are not legible at
all, so the second contributing building remains the weakest volume;
the porte-cochere reads as a thin flat slab on posts and the bell is
not visible in the front view. Flat cream roof planes still dominate
the towers from above.

Regression check: no stage regression — selective sheds and lattice
grid improve on stage-3 patterning without disturbing massing,
arbor/porte-cochere stay inside the envelope, garage offset unchanged.
Footprint fit stays 3.0: overall width 25.3 m still exceeds the
24.0 m outline. Next round: make garage south doors/shutters/balcony
legible (geometry contrast, not just code presence), thicken/tile the
porte-cochere roof, enlarge bell.
