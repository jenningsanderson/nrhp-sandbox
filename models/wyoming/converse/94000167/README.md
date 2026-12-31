---
nrhp_ref: '94000167'
name: Douglas City Hall
state: wyoming
county: Converse
city: Douglas
address: 130 S. Third St.
gers_id: de6e0a80-4c14-4ef0-b17e-377bb61b4721
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; provisional identity; L-shaped outline vs documented compact
  rectangle, west wing may be merged neighbour
footprint_problem: wrong-shape (L-shaped footprint vs rectangular nomination; identity
  provisional)
lon: -105.3844335
lat: 42.7578866
eave_height_m: 7.7
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000167
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; provisional identity; L-shaped outline vs documented compact
    rectangle, west wing may be merged neighbour
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3844335
  lat: 42.7578866
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000007000000f970242b9a585ac0d65240daff60454053944be397585ac030568ad3ff6045404d7853db97585ac0df443ef905614540ebb6faa09d585ac0eb7c2e0906614540fdf3d9a69d585ac02346747401614540cff176299a585ac0294b636a01614540f970242b9a585ac0d65240daff604540
  bbox:
  - -105.3846223
  - 42.7578072
  - -105.3842686
  - 42.7579967
publishable: false
---

# 94000167 - Douglas City Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared/iterated. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD at stage 3 (judge mean 2.4) / stage 5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos; Section 7 (3 pp.) read, photos viewed (1990, Richard Collier, east front/south side/north+west rear). 1915-16 two-story brick Georgian Revival city hall/fire station/jail, rectangular, symmetrical east facade, moderate hip clay-tile roof, exposed rafters, broken-pediment entry with ram's-head medallion and CITY HALL inscription, central 3-panel window with scrollwork, north ground windows vs south fire doors (>8x12 ft, enclosed with paneling + cedar mansard overhang), soldier string course, terra-cotta keystones, three-story rear hose tower offset 5.5 ft south of centreline with round east window, louvered upper 4 ft, hipped cap; south elevation 2 ground/3 upper windows, north regular bays, west rear mixed fenestration.

## Match decision / footprintProblem evidence

PROVISIONAL: top candidate de6e0a80 accepted (dist 18.3 m, 508 m2, east face 20.8 m, depth 28.9 m, L-shaped with SW notch). Neighbour 08f518aa 'The Enterprise' (14.9x19.6 m) rejected by name and by address order (130 S. Third is the southern building). East-front width and long north/south elevations converge with de6e0a80, but footprintProblem is real: nomination says rectangular, footprint is L-shaped and deep — west wing may include later/merged fabric; hose tower placed at its west end. Web check 2026-12-30 confirms building extant/commercial, ram medallion, hose tower. Anchor unverified; judge/coordinator should verify identity on imagery before trusting footprint fit.

## Stages

1 Massing: east main block + west wing under hips, hose tower. 2 Openings/features: east front (north windows, enclosed fire doors, entry, 4+central upper), south/north/west windows, tower round+narrow windows, chimney, steps. 3 Materials: pilasters/entablature/broken pediment/medallion, cedar overhang, string course, louvered tower top, water table, rafter brackets. Render (SE, front+side photo viewpoint) viewed: front asymmetry and rear tower read correctly.

## Palette / heights

Red brick, clay-tile hip (reddish), terra-cotta trim, dark sash, cedar overhang. Eave 7.7 m, ridge 9.9 m, hose tower cap 13.9 m — photo-estimated.

## Gaps / unmodelled complex members

Identity/footprint provisional (above); jail basement window wells/bars, interior, siren/rail on tower not modelled. No Mapillary used; imagery check recommended for identity.

## Stage 5 fix (HELD at stage 3, mean 2.4; PENDING-REJUDGE)

Identity/footprint could not be resolved from the cached evidence -- nothing in Section 7 or the photos proves whether the L footprint's west wing is historic fabric or merged later fabric, and no defensibly better footprint was evidenced -- so the plan is kept honest, FOOTPRINTS unchanged, and identity remains PROVISIONAL with footprintProblem wrong-shape. Within that, the judge's concrete fixes are applied: east block and west wing unified at equal eaves/ridges under steeper moderate clay-tile hips (ridge 10.8 m) with deep overhangs and rafter tails; hose tower rebuilt tall and slender (2.8x2.8 m, was 4x4) at the documented 5.5 ft south offset from centreline, with round east window, narrow sash, louvered upper section on all four sides and hipped cap (14.2 m); all upper windows corrected from arches to rectangular Georgian sash with terra-cotta keystones; entry pediment/pilasters enlarged with ram medallion disc and CITY HALL inscription plaque (letter ticks, lettering not modelled); enclosed fire doors rebuilt as panelled enclosures with top light strip under a thicker cedar mansard overhang on brackets; chimney seated through the roof slope; south 3-upper/2-ground, north regular bays, west three doors + upper sash per Section 7. Regression/detail check: opening counts/rhythms regular on every elevation, no overlapping openings, no complexity without evidence, silhouette/tower/chimney/signage checked against the 1990 photos; render.png re-rendered from the southeast front/side viewpoint and a northwest rear check view compared (tower/chimney/north bays read correctly). Remaining gaps: provisional identity and L-vs-rectangular footprint unresolved (imagery/map verification against the Enterprise-named neighbour still owed by coordinator/judge), jail basement window wells/bars and tower siren/rail not modelled. `candidate.gltf` equals `rounds/stage-5.gltf` (hash-identical, fresh no-arg run verified).

## Judge reviews

# 94000167 Douglas City Hall — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos (1990, Richard Collier), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 04aaf3270d6b4305631497828af0677e4753793343358422ba59094903b68a8d).

## Evidence summary
1915–16 two-story brick Georgian Revival city hall/fire station/jail: **rectangular** plan, symmetrical east facade, moderate hip clay-tile roof with exposed rafters, broken-pediment entry with ram's-head medallion and CITY HALL inscription, central three-panel window, north ground windows versus south enclosed fire doors under cedar mansard overhang, soldier string course, terra-cotta keystones, three-story rear hose tower offset south of centreline with round east window, louvered upper section and hipped cap. Chosen footprint is L-shaped and deep (508 m2) with identity explicitly provisional.

Identity flag: provisional
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.4 |

Verdict: HELD

Pass-bar assessment: fails all three — mean 2.4 < 3.5, categories below 3, footprint 2.0 < 3. Provisional identity with an L-shaped footprint contradicting the rectangular nomination must not pass on component appearance. Ship with honest quality noted; iterate.

## Largest discrepancy
Plan/massing: the model is an L-shaped, deep two-wing block under merged low hip slabs, while the nomination and photos show a compact rectangular block with a moderate, clearly hipped clay-tile roof and a tall, slender rear hose tower. The modelled hose tower is squat and wide, and the west wing may be later/merged fabric — identity and footprint must be resolved before facade detail matters.

## Other discrepancies
- Upper windows are coded/rendered as tall arches; photos show rectangular Georgian sash with terra-cotta keystones — a silhouette/detail error.
- Broken pediment, pilasters and ram medallion are token-sized and unreadable; no CITY HALL inscription; central three-panel window does not read.
- Enclosed fire doors are black slabs under a thin red shed, not panelled enclosures under a cedar mansard overhang; front asymmetry is exaggerated by window darkness.
- Chimney appears to float above the roof slope in render (base not visibly seated); rafter tails/string course barely read.
- Brick/clay-tile colours in code are plausible; pale walls in render are a texture-averaging artifact.

## Fixes
1. Verify identity on imagery/map against the Enterprise-named neighbour and address order; if the L footprint includes merged fabric, model only the rectangular historic block and flag the remainder, or rematch.
2. Rebuild as a rectangular block with moderate hip roof, exposed rafters, and a tall slender hose tower with round window, louvered top and hipped cap at the documented offset.
3. Replace arched upper windows with rectangular sash + keystones, enlarge entry pediment/medallion, panel the fire-door enclosures, seat the chimney, and re-render east-front and rear-tower photo views.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached Section 7/photos, README, render.png and sculpt.py. `candidate.gltf` verified hash-identical to `rounds/stage-5.gltf` (md5 2350a85fefbb67bbfadf9a336d0d6452), distinct from stage 3.

Identity flag: provisional
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.6 |

Verdict: HELD

Pass-bar assessment: fails all three — mean 2.6 < 3.5, categories below 3, footprint 2.0 < 3. Provisional identity with an L-shaped footprint contradicting the rectangular nomination must not pass on component appearance; the fixer correctly kept the plan honest rather than resolving it.

## Largest remaining discrepancy
Plan/massing and identity: the model remains a deep L-shaped two-wing block under one merged clay-tile roof mass, while the nomination/photos show a compact rectangular block; whether the west wing is historic or merged later fabric is unresolved, and the Enterprise-named neighbour check is still owed. Facade fixes cannot cure that.

Improved vs stage 3 (2.4 → 2.6), no regression in mean. Per-fix: equal eaves/ridges and steeper hips with rafter tails — roof reads more unified, but as an oversized merged slab over the L; hose tower rebuilt tall/slender 2.8×2.8 m at documented offset with louvered top/hipped cap — better proportioned, yet in render it sits small at the rear corner, round east window does not read (small square opening visible) and louvers show on one face only; arched upper windows corrected to rectangular Georgian sash with keystones — effective and regular; entry pediment/pilasters/medallion/CITY HALL plaque enlarged — still token-sized in render, lettering absent, central three-panel window weak; fire-door enclosures panelled under thicker cedar mansard — panels read, overhang reads as a plain red shed roof; chimney seated — effective, still pale; south/north/west fenestration per Section 7 — regular.

Regression/detail check: opening counts/rhythms regular on visible elevations, no overlapping openings, no complexity without evidence; silhouette checked against 1990 photos — hose tower, chimney, pediment and overhang present, but tower height/round window and entry ornament under-read. No dormers/signage beyond the documented inscription added.

Next fixes: 1. Verify identity on imagery/map against the Enterprise-named neighbour and address order; if the L includes merged fabric, model only the rectangular historic block and flag the remainder, or rematch. 2. Break up the merged roof mass to the documented moderate hip. 3. Enlarge hose-tower presence with a readable round window and four-face louvers; enlarge pediment/medallion/central window. 4. Re-render east-front and rear-tower photo views.
