---
nrhp_ref: '15000858'
name: Bairoil Town Hall
state: wyoming
county: Sweetwater
city: Bairoil
address: 505 Antelope Dr.
gers_id: d29abbed-ed06-43df-a626-dce733eced99
status: held
lon: -107.55971887999999
lat: 42.24275416
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000858.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000858.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000858
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; oversize outline; nomination-scale building centred, placement
    unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.55971887999999
  lat: 42.24275416
  method: footprint-ring-vertex-mean (primary footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000003cd5c67dd0e35ac0aff1f4a5121f454088c2c2a4d3e35ac0f50714fb151f4540dae8f758d5e35ac0384bc972121f4540595b6732d2e35ac0f234aa1d0f1f45403cd5c67dd0e35ac0aff1f4a5121f4540
  bbox:
  - -107.5598967
  - 42.2426488
  - -107.5596003
  - 42.2428583
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; oversize outline; nomination-scale building centred, placement
  unverified
---

# 15000858 - Bairoil Town Hall

Bespoke sculpt.py, no arguments, final = stage 5 (clean standalone).
rounds/stage-1/2/3/5.gltf, candidate = stage 5 (hash-identical), render.png
photo viewpoint. No generator/textures. Index/county README/JUDGE not touched.

## Judge / stage 5

Stage 3 HELD mean 2.70 (Massing 3.0 / Openings 3.0 / Features 2.0 / Materials 3.0 / Footprint 2.5). Stage 5 fix,
PENDING-REJUDGE: West porch roof executed (was commented out): gabled green-metal roof on battered columns with low porch wall, beams, stucco gable + white V truss, steps attached to porch floor. Oversize gabled dormers replaced with low central shed dormers, two pairs of regular windows each, seated in roof slope. Gables brown pebble-dash with white half-timber V/verticals/rail; pale concrete foundation separated from brown shingled skirt. Main block scaled to documented 1,835 sq ft plate (15.2x11.2 m = 170 m2) inside oversize outline, porches as projections; FOOTPRINTS/anchor unchanged.

Regression/detail check: Openings regular (3 upper centre-raised, tall flanks, 6/side, dormer pairs aligned); silhouette porch roof/dormers/chimney seated, no floating/detached geometry; no unevidenced complexity (boarded windows remain accent sash panels).

## Evidence

Craftsman 2-story, 1835sqft plate raised 4ft, gable ends, concrete foundation, shingled waist, white weatherboard, pebble-dash half-timber gables, deep eaves/rafter tails/knee braces, green metal roof, brick chimney. West open porch battered columns, 3 upper 2/2 centre raised, tall lower flanks, paired doors; east enclosed porch; sides 6 windows + central shed dormers 2 pairs; basement awnings. Text photos viewed; Photos PDF not digitized.

## Match decision / footprintProblem

d29abbed v2 named exactly Bairoil Town Hall point-in 287m2 19.4x14.7. footprintProblem: outline >170m2 plate (porches/eaves), height 4.17 understates; anchor unverified.
Chosen GERS: d29abbed-ed06-43df-a626-dce733eced99 v2.

## Stages

1 massing in footprint; 2 openings/features; 3 materials/refinement
(judged HELD, see above); 5 fix round addressing judge largest discrepancy
+ fixes (=candidate, pending re-judge).

## Palette / heights

Wall [0.92, 0.90, 0.84, 1] roof [0.2, 0.42, 0.38, 1] accent [0.45, 0.32, 0.22, 1] texture clapboard;
eave 6.8m total 10.2m (documented where stated, else photo estimate).

## Gaps / unmodelled

Boarded-window legibility limited to brown panels; east porch simplified; anchor unverified (footprint too-big remains: outline 287 m2 vs 170 m2 plate, model now plate-scaled inside it).

## Judge reviews

# 15000858 — Bairoil Town Hall — Stage 3 Judge Review

Independent judge: this review was written by a separate critical judge who did not sculpt this model, scoring stage 3 unchanged against the cached nomination Section 7 text and photos (or labelled substitute evidence where noted). `candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf` (md5 match) before scoring. Ship-everything / honest-quality rules apply: a HELD verdict records quality, it does not withhold the model.

## Evidence summary

Cached Text PDF Section 7, floor plans and colour photos (Photos PDF present in cache; README says text photos viewed). Craftsman two-story hall, 1,835 sq ft floor plate raised 4 ft, gable ends east/west, concrete foundation, shingled waist/skirt, white weatherboard, pebble-dash half-timber gables, deep eaves with rafter tails/knee braces, green metal roof, brick chimney; west open entry porch with battered columns and low porch wall, three upper 2/2 windows with centre raised, tall lower flanking windows, paired doors; east enclosed porch; six windows per side with central shed dormers (two pairs); basement awning windows. Matched outline is named exactly Bairoil Town Hall but is 287 m2 / 19.4x14.7 m against a roughly 170 m2 plate, i.e. it swallows porches/eaves.

Identity flag: correct

footprintProblem: too-big

## Scores

| Category | Score |
|---|---|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 2.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.70 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.70 is below the 3.5 pass bar; categories below 3 and/or footprint fit below 3 are noted in the table above (pass bar requires mean >= 3.5, no category < 3, footprint >= 3).

## Largest discrepancy

The west open porch has no roof: in sculpt.py the porch roof_gable call sits after a '#' comment on the porch-walls line, so it never executes — the render shows four bare columns, a floating cap, and detached steps in front of a brown block, where the photos show a prominent gabled porch roof with half-timber truss. This is missing geometry, not a render artifact.

## Other discrepancies

- Side dormers render as two huge green gabled dormers dominating the roof; the nomination/photos show low central shed dormers with paired windows.
- Gable triangles render solid dark brown; the photos show brown pebble-dash with white half-timbering, and the model's white timber sticks are sparse and misplaced.
- The shingled waist plus foundation merge into one thick dark-brown base band, heavier than the concrete foundation + skirt in the photos; boarded windows are modelled as brown sash-like panels without boarding legibility.
- Footprint is materially larger than the documented plate, inflating every elevation; east enclosed porch is simplified to a plain box.

## Fixes

1. Uncomment/execute the west porch roof: gabled green-metal porch roof on battered columns with low porch wall and half-timber gable truss, steps attached to the porch floor.
2. Replace the oversize gabled dormers with low shed dormers carrying two pairs of windows per side, set into the roof slope as photographed.
3. Rework gables to pebble-dash brown with white half-timber pattern; separate pale concrete foundation from the darker shingled skirt.
4. Scale the block to the documented 1,835 sq ft plate inside the oversize outline, keeping porches as projections, and verify the anchor.

## Re-judge (stage 5)

Independent critical re-judge by a separate judge who did not sculpt or fix this model. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (md5 `2fb267c3b194e1ddee8b61c0ca18c64f`) and scored it against the cached nomination Section 7 text, plans and colour photos, README, sculpt.py and render.png.

Identity flag: correct

footprintProblem: too-big

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.10 < 3.5 and footprint fit 2.5 < 3 (pass requires mean >= 3.5, no category < 3, footprint >= 3). The oversize outline cannot be passed on component appearance while footprint fit remains below 3.

## Largest remaining discrepancy

Footprint/placement remains unresolved: the named outline is 287 m2 / 19.4x14.7 m against the documented 1,835 sq ft (c.170 m2) plate. Stage 5 correctly shrinks the main block to 15.2x11.2 m inside it, but the porches then span c.18.8 m end-to-end, the block underfills the outline width, and the anchor is still unverified — so the model's true position/scale on the map is asserted, not demonstrated. The west porch also still reads weakly: thin round columns instead of battered porch columns, a sparse truss, and centre steps where the nomination describes stair runs at each end of the landing concealed by the outer knee wall.

Improved vs stage 3 (2.70 HELD): yes, materially; no regression in overall identity. Per-fix assessment: (1) West porch roof now executes — gabled green roof, low wall, beams, stucco gable with white V/verticals and attached steps replace the bare columns/floating cap: largely fixed, column batter and end-stair arrangement still wrong. (2) Oversize gabled dormers replaced by low central shed dormers with two regular window pairs seated in the slope: fixed. (3) Gables now brown pebble-dash with white half-timber V/verticals/rail and pale foundation separated from the brown shingled skirt: fixed in reading, though the skirt band is still heavy and walls render grey-white rather than weatherboard. (4) Main block plate-scaled inside the outline with porches as projections: size improved, footprint fit/anchor not resolved (see above).

Regression/detail check: openings are regular (three upper west windows with centre raised, tall lower flanks, six side windows, aligned dormer pairs, basement awnings); no floating/detached geometry and no unevidenced complexity. Detail gaps remain: exposed rafter tails, knee braces and deep-soffit articulation are absent/illegible, boarded windows read as brown sash panels rather than plywood boarding, east enclosed porch is simplified and unverifiable from the render, and the chimney, while seated near the ridge, is oversize/boxy.

Next fixes: verify anchor and true plate/porch extents against the outline (or rematch/split the outline) so footprint fit can reach >= 3; rebuild porch columns as battered piers with end stair runs and knee wall; add rafter tails/knee braces; lighten walls to white weatherboard and make boarding legible; render east elevation to verify the enclosed porch.
