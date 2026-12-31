---
nrhp_ref: '94000741'
name: Fremont, Elkhorn & Missouri Valley Railroad Passenger Depot
state: wyoming
county: Converse
city: Douglas
address: 121 Brownfield Rd.
gers_id: 74a7dd6c-e022-4c53-93a9-5c68733a2e4d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; provisional unnamed museum-grounds identity; footprint shorter
  than documented length, bay side inferred
footprint_problem: wrong-shape (footprint 17.8x9.7 m vs documented 19.6x8.0 m; identity
  provisional)
lon: -105.4002588
lat: 42.7591375
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000741
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; provisional unnamed museum-grounds identity; footprint shorter
    than documented length, bay side inferred
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.4002588
  lat: 42.7591375
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 010300000001000000050000000dfad2db9f595ac05b41d3122b614540da20938c9c595ac0863c821b29614540f27c06d49b595ac07369fcc22b6145403d98141f9f595ac0486e4dba2d6145400dfad2db9f595ac05b41d3122b614540
  bbox:
  - -105.400382
  - 42.759067
  - -105.400136
  - 42.759208
publishable: false
---

# 94000741 - Fremont, Elkhorn & Missouri Valley Railroad Passenger Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared/iterated. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD at stage 3 (judge mean 2.7) / stage 5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos; Section 7 read (OCR-duplicated columns), photos viewed (1994, Richard Collier, NW/SW front, WSW front, SSE side, ENE rear; captions 100 Walnut St). 1886 one-story wood depot, documented 64'2in x 26'2in, shingled gable roof supported by 6 ornamental brackets per side, balloon frame, horizontal siding, railroad-tie foundation, two brick chimneys, 4-window bay dominating west/main facade, symmetrical door+window either side of bay, third larger freight door at south end, east facade similar without bay, gable ends horizontal siding with trim molding, double-hung two-pane sash, transoms over doors. Now Douglas Railroad Interpretive Center, 121 Brownfield Rd (web check 2026-12-30).

## Match decision / footprintProblem evidence

PROVISIONAL: nearest candidate 74a7dd6c accepted (dist 21.9 m, 173 m2, rotated rectangle 17.8x9.7 m at -22 deg). Dimension convergence is approximate vs documented 19.6x8.0 m (footprint shorter/wider, area 173 vs 157 m2) and rail-parallel rotation supports it; axis-aligned neighbour 100b6899 (18.2x10.9 m) rejected as less rail-aligned and wider. footprintProblem: museum grounds hold other rail vehicles/structures, no Overture name — identity is provisional and bay modelled on SW long side. Anchor unverified.

## Stages

1 Massing: gabled depot + protruding bay. 2 Openings/features: 4 bay windows, symmetric doors/windows, freight door SE end, NE/gable windows, two chimneys, eave brackets. 3 Materials: tie-foundation band, trim boards, platform. Render (S/SW) viewed: bay, doors, chimneys, bracketed eaves read correctly.

## Palette / heights

Weathered light horizontal siding, dark shingles, dark sash, brick chimneys. Eave 3.5 m, ridge 6.0 m — photo-estimated.

## Gaps / unmodelled complex members

Identity provisional (above); interior five spaces, freight depot 100 yd north, rail cars not modelled. No Mapillary used.

## Stage 5 fix (HELD at stage 3, mean 2.7; PENDING-REJUDGE)

Judge largest discrepancy addressed as far as the unchanged footprint allows: the plan is narrowed to the documented 26'2" (8.0 m) width inside the 17.8x9.7 m footprint so the four-window bay projects clearly (0.85 m) to the footprint edge with narrow bay side units and a continuous eave over it; roof overhang reduced. The documented 64'2" (19.6 m) length cannot be reached inside this footprint, so the length mismatch remains flagged. Doors rebuilt panelled with transoms fully below the eave, freight door distinguished larger with panel/brace trim, six readable dark ornamental brackets per side, two brick chimneys with caps through the ridge, railroad-tie foundation band with regular tie ends, grounded platform, two-pane sash with trim, gable-end trim molding bands. footprintProblem: wrong-shape and identity PROVISIONAL remain -- unnamed footprint in museum grounds, dimension convergence approximate, bay side inferred; no defensibly better footprint was evidenced, so FOOTPRINTS is unchanged. Regression/detail check: main-facade symmetry regular (door+window either side of bay, freight door at south end), rear six sash regular, no overlapping openings, brackets/chimneys/no-signage checked against the 1994 photos; render.png re-rendered from the main-facade viewpoint and a gable-end check view compared. Remaining gaps: provisional identity (museum-grounds confirmation still owed), length short of documented, interior five spaces/freight depot/rail cars not modelled. `candidate.gltf` equals `rounds/stage-5.gltf` (hash-identical, fresh no-arg run verified).

## Judge reviews

# 94000741 Fremont, Elkhorn & Missouri Valley Railroad Passenger Depot — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos (1994, Richard Collier), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 c12e9848d8fe55c19a35832105afc93185f784c723e8da05165ca58ec2a49cbf).

## Evidence summary
1886 one-story wood depot, documented 64'2" × 26'2" (19.6 × 8.0 m), shingled gable roof on six ornamental brackets per side, horizontal siding, railroad-tie foundation, two brick chimneys, four-window bay dominating the west/main facade with symmetrical door+window either side, larger freight door at south end, east facade similar without bay, double-hung two-pane sash, transoms over doors. Chosen footprint is 17.8 × 9.7 m, unnamed, in museum grounds; identity provisional.

Identity flag: provisional
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.7 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.7 < 3.5, categories below 3, footprint 2.5 < 3. Provisional identity and a shorter/wider footprint than documented must not pass on component appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
Footprint/proportions: the modelled building is shorter and wider than the documented 19.6 × 8.0 m depot, and the signature four-window bay is nearly flush with the wall under an oversized roof overhang, whereas photos show a long, narrow depot with a clearly projecting bay. Combined with unnamed museum-grounds identity, the model cannot be trusted as this depot yet.

## Other discrepancies
- Doors are tall black slabs with transoms clipped by the eave; photo doors are panelled with visible transoms and trim.
- Six ornamental eave brackets per side are invisible in render; eave overhang is exaggerated relative to wall height.
- Chimneys are small pale blocks, not brick stacks; tie foundation is a thin black line and platform is a floating pale slab.
- Sash windows are dark slits without two-pane division/trim; gable-end siding/trim and freight-door distinction do not read.
- Horizontal siding colour in code is plausible weathered wood; flat render shading understates it.

## Fixes
1. Confirm identity in museum grounds (imagery/map, rail alignment, bay side) against the rejected axis-aligned neighbour; if confirmed, stretch plan toward documented 19.6 × 8.0 m proportions within the footprint or flag the mismatch explicitly.
2. Project the bay clearly, reduce roof overhang, and add six readable brackets per side.
3. Rebuild doors with panels/transoms below the eave, brick chimneys, tie foundation, trim boards and two-pane sash; re-render main-facade and gable-end photo views.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached Section 7/photos, README, render.png and sculpt.py. `candidate.gltf` verified hash-identical to `rounds/stage-5.gltf` (md5 9dc0e6517bd8e84219f1c8d9eb2e125b), distinct from stage 3.

Identity flag: provisional
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.9 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.9 < 3.5 and footprint 2.5 < 3 (no category below 3 otherwise). Provisional unnamed museum-grounds identity and a footprint shorter than the documented 19.6 m length must not pass on component appearance.

## Largest remaining discrepancy
Identity/footprint proportions: the 17.8×9.7 m unnamed footprint cannot contain the documented 64'2" × 26'2" (19.6 × 8.0 m) depot at full length, the bay side is inferred, and museum-grounds confirmation against the rejected axis-aligned neighbour is still owed. The narrowed plan improves proportions inside the outline but does not resolve which building this is.

Improved vs stage 3 (2.7 → 2.9), no regression in mean. Per-fix: plan narrowed to documented 8.0 m width with bay projecting 0.85 m to footprint edge — effective, bay now reads, though still modest versus the dominating bay in photos; roof overhang reduced — effective; doors panelled with transoms below eave and freight door distinguished — effective, symmetry reads; six ornamental brackets per side — present as small dark blocks, readable but crude; two brick chimneys with caps through ridge — present, render dark rather than brick-red; tie foundation with tie ends and grounded platform — effective, platform no longer floats; two-pane sash with trim and gable-end molding — present and regular.

Regression/detail check: main-facade symmetry (door+window either side of bay, freight door at south end) and rear/gable openings regular, no overlapping openings; silhouette checked against 1994 photos — gable roof, two chimneys, projecting bay and bracketed eaves present, no signage in evidence and none added, no detail-class error.

Next fixes: 1. Confirm identity in museum grounds (imagery/map, rail alignment, bay side) against the rejected neighbour; if confirmed, either accept/flag the length shortfall explicitly in quality fields or seek a footprint that fits 19.6 m. 2. Deepen the bay projection toward photo dominance if the footprint allows. 3. Make chimneys read as brick and brackets as ornamental profiles. 4. Re-render main-facade and gable-end photo views.
