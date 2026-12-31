---
nrhp_ref: '91001024'
name: St. Matthew's Episcopal Church
state: rhode-island
county: Bristol
city: Barrington
address: 5 Chapel Rd.
gers_id: 4467b210-cf2a-490f-a034-1a6cd3b195e3
overture_version: 2
status: held
lon: -71.34265486428572
lat: 41.74311253571428
eave_height_m: 5.6
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001024
sculpt: sculpt.py
anchor:
  lon: -71.34265486428572
  lat: 41.74311253571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c000000de2c149ff1d551c02d921bea1cdf44407e24dbaff1d551c01a91836d1fdf4440a72787aaf3d551c0c05f27501fdf4440f5dbd781f3d551c02fb8301c19df4440f629c764f1d551c0b2683a3b19df444049282268f1d551c0cf6740bd19df4440bdca3560ebd551c01cbdd0121adf4440b7dc4f7cebd551c0020d36751edf4440e1ce2ad8ebd551c0858f2d701edf44405e4c33ddebd551c0b42737401fdf44401c469ca9ebd551c0d2ca187a1fdf4440ffe7d5a5ebd551c067e613c31fdf444040d763c7ebd551c0eac42f0620df44409f24b8ecebd551c055336b2920df44409936d208ecd551c01f7ccd1720df4440aba1c332ecd551c07923f3c81fdf4440da53724eecd551c0a2a2a0ca1fdf44406ffc3f3decd551c01949ccfd1fdf4440aba1c332ecd551c019a5f04520df444057169689ecd551c0a2e41fc720df4440a5822ff1ecd551c0b421ffcc20df44404bdb0940edd551c0c0a1a64c20df4440ce5d013bedd551c085ffbe901fdf4440b0726891edd551c00882b68b1fdf44405d5d047cedd551c0c299a95a1cdf444055359c8df0d551c05d305d2d1cdf44409d121093f0d551c0a40a35f91cdf4440de2c149ff1d551c02d921bea1cdf4440
  bbox:
  - -71.3429972
  - 41.7429538
  - -71.3424912
  - 41.7431885
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; merged complex footprint; church modelled, parish hall/connector
  not modelled
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; merged complex footprint; church modelled, parish hall/connector
    not modelled
  sculptor_agent: b3d2a3c5-90a0-4f2b-b2fe-f584a389e6e5
  judge_agent: 4272c76c-41fc-4d5d-9d88-a00f04e8da75
  fix_agent: a5b2ba24-7ff2-4707-806b-d7e78e66fd9e
  rejudge_agent: cc67e2a3-d32f-42c5-82a1-7133341164b4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001024 — St. Matthew's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Match decision

Chosen 4467b210 score55.9 dist6.5m name-sim0.90, margin over 27.1. Confident. Merged complex footprint: church (east) modelled only; parish hall west + 1960s connector south flagged, not modelled. Anchor = footprint ring vertex-mean (-71.34265486428572, 41.74311253571428), never the NRHP point.

## Evidence

Section 7 + Photos p.1: tall 1-story end-gabled shingled nave, polygonal hip apse north, thin 3-story cylindrical tower/conical roof, east entrance porch, paired nave windows, high apse windows, louvered belfry.

## Model / stages / heights

1 nave/apse/tower/porch massing; 2 paired windows, apse windows, doors/steps, cross; 3 shingle palette, brick base, cornice/belfry bands, louver boxes narrowed after render. Render vs photo: tower/cone + steep nave roof dominate as in photo; apse partly occluded in iso view. Eave 5.6m / total 16.0m (see sculpt.py height note).
Gaps/inference: unseen elevations follow documented rhythm; fine ornament is
bands/blocks; no Mapillary used (NPS photos sufficient).

## Stage-5 fix round (2026-12-30, after judge HELD 3.10)

Addressed judge fixes 1-5: ACCENT recolored brick red (foundation bands,
nave chimney, tower base); belfry louvers now dark panels flush with the tower
cylinder with trim slats; apse cross white trim; trim whitened to near-white in
candidate. Narrow tower windows added at first-story (larger) and second-story
levels on E/NE/N faces. Nave windows are true pairs, vestibule bay triple,
apse continuous sill band and shed hood over secondary door added. East porch
opened up (deck, parapet, turned post, arch + key block, roof continuing nave
slope); brick nave chimney added. Parish hall (contributing) and 1960s
connector now modelled as footprint masses west/south with paired windows, so
the merged footprint is no longer mostly empty; hall/connector dimensions are
footprint-derived inference. Not implemented: shingle wall texture — sculpt
library has no shingle kind (clapboard courses retained as closest). Regression
check vs stage-3: regular paired rhythm, cross retained (not spire), no
complexity without evidence. `rounds/stage-5.gltf` = candidate, rebuilt exit 0,
rendered (incl. mirrored north view) vs nomination photos. Awaiting re-judge;
front-matter status/quality unchanged.

## Judge reviews

# Judge review — 91001024 St. Matthew's Episcopal Church

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos (photo 1 NE view, photo 2 office wing/church, photo 3
church/parish hall; cache extracts 91001024-01 plus Photos PDF pp. 3-5
rendered from cache) and `judge-render.png` rendered from
`candidate.gltf` with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3.

Final scores: 4/3/3/2.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Tower has no first/second-story windows and the brick foundation, belfry louvers and apse cross are rendered in blue-grey accent
footprintProblem: merged

## Per-category justification

- Massing/roof 4/5: Tall 1-story end-gabled nave (eave 5.6 m, ridge
  9.6 m), polygonal north apse and extremely thin 3-story cylindrical
  tower with tall conical roof (total 16.0 m) match Section 7 and photo 1;
  the tower/cone silhouette dominates correctly. Deductions: apse roof is
  a pyramid rather than the documented hip-roofed polygonal form; the east
  entrance porch is an enclosed solid-walled block with shed roof, not the
  documented open porch under a continuation of the gable slope with arch,
  key block and turned post on a parapet railing.
- Openings/bays 3/5: Three nave bays per side and three high apse windows
  are present at regular rhythm. Deductions: paired nave windows are single
  wide units (1.7 m) rather than pairs, and the vestibule bay's triple
  window is missing (east middle window sits behind the solid porch);
  the tower has no windows at all, missing the documented "narrow
  rectangular windows at first- and second-story level, the ones above
  smaller than those below" (clearly visible in photos 1 and 3); secondary
  apse/tower door lacks its shed hood; apse continuous sill band missing.
- Features 3/5: Belfry cornice bands, tower story band and apse cross are
  present — cross is correct (visible in photo 1), not a spire/finial
  confusion. Deductions: belfry louvers are eight protruding blue-grey
  boxes reading as shutters rather than louvered openings; the tall brick
  chimney on the nave roof (prominent in photos 2 and 3) is missing;
  porch arch/post/parapet and gable cornice returns missing; no signage
  modelled (church sign in photo 1 omitted — acceptable, not a defect).
- Materials/color 2.5/5: Dark brown shingled walls and dark asphalt roof
  are correct in value, but wall texture is `clapboard` lines rather than
  shingle, trim is cream rather than white, and the accent color
  (0.55,0.62,0.66 blue-grey) is used for the foundation band, belfry
  louvers and cross — the foundation is documented brick (visible in
  photos) and renders as a conspicuous blue-grey plinth in
  `judge-render.png`. This is the category below the pass floor.
- Footprint fit 3/5: The church model sits accurately in the east portion
  of the merged complex footprint (nave u 2.9..11.1, apse to v 8.4, tower
  centre u 10.8/v 5.2, porch to u 13.0, all matching footprint vertices).
  Score capped at 3 because the footprint is the whole U-shaped complex
  (u -28.4..13.6, v -17.5..8.4): the contributing 1893 parish hall to the
  west and the 1960s connector to the south are flagged but not modelled,
  so most of the footprint area is empty.

## Identity assessment

Confident match (score 55.9, 6.5 m, name similarity 0.90, clear margin);
not assumptive and not wrong-footprint. Explicit partial-complex concern:
this is a church-only model inside a merged parish-complex footprint.
Parish hall is a contributing structure, so the omission is material and
must stay flagged in README/index; the connector is non-contributing.
Anchor verified flag is justified for the church portion.

## Regression/detail check

Bay rhythm regular (three bays/side, apse windows evenly spaced); no
irregular-window regression and no complexity without evidence.
Silhouette: conical tower roof and apse cross correct; missing nave
chimney is the main silhouette omission. Louver boxes are
over-complicated in form (protruding blocks) relative to evidence.

## Concrete fix instructions (fix round)

1. Recolor accent uses: brick-red foundation band, dark louver openings
   flush with the tower cylinder, dark/white cross; whiten trim; use a
   shingle wall texture if available.
2. Add narrow tower windows at first- and second-story levels (upper
   smaller), on the photographed faces.
3. Make nave windows true pairs, add the vestibule triple window, apse
   sill band, and shed hood over the secondary door.
4. Open up the east porch (posts/parapet/arch instead of solid walls,
   roof as continuation of nave slope) and add the brick nave chimney.
5. Either model the parish hall (contributing) as a second mass in the
   west footprint or keep the merged/partial flag prominent; do not
   silently present the church as the whole complex.

## Independent re-judge — stage 5 (2026-12-30)

Independent re-judge (did not sculpt or fix stage 5). Rendered
`candidate.gltf` (= `rounds/stage-5.gltf`, md5 identical) to
`rejudge-render.png` with `pipeline/render_gltf_png.py` via
`~/.local/bin/uv`, compared with cached nomination photo 91001024-01
(NE view; 02/03 extracts are caption pages), Section 7 text, README
stage-5, `sculpt.py`, and stage-3 render for regression. Pass bar:
mean >= 3.5, no category < 3, footprint >= 3.

Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Connector/office wing stops at the church's west wall instead of running across the church's south end, leaving the footprint's south-east strip (u 2.9..13.6, v approx -14.3..-6.6) empty, and its documented broad north-wall windows are missing
footprintProblem: merged

- Massing/roof 3.5/5: Church nave/apse/thin cylindrical tower with
  conical roof still dominates correctly; contributing parish hall now
  modelled as cross-gabled T-plan mass (documented) and connector as a
  long low wing, so the U-complex reads. Deductions: apse roof remains a
  pyramid vs documented hip; hall/connector heights and roof forms are
  footprint inference; connector truncated at church (above).
- Openings/bays 3.5/5: True paired nave windows, vestibule triple, high
  apse windows with sill band, and narrow tower windows at first
  (larger) and second story on E/NE/N faces — all as documented.
  Deductions: hall windows only on end walls, connector windows only on
  south wall (broad north windows overlooking parking lot missing),
  windows are dark slabs without the photographed white architrave trim.
- Features 3.5/5: Open east porch with parapet, post, arch/key block and
  slope roof; brick nave chimney; flush dark belfry louvers with trim
  slats; white apse cross (correct, not a spire). Deductions: porch arch
  reads as a solid beam band; gable cornice returns still absent.
- Materials/color 3.5/5: Brick-red foundation/chimney/tower base, white
  trim/cross, dark louvers — the blue-grey accent defect is gone.
  Deduction: wall texture remains clapboard, not shingle (library limit,
  disclosed in README).
- Footprint fit 3/5: Church and hall sit accurately in their footprint
  portions and the merged footprint is no longer mostly empty.
  Capped at 3: footprint is still the merged complex; connector south
  wall at v -12 vs footprint south edge approx -14.3, the south-east
  strip south of the nave is unmodelled, and hall cross-wing overshoots
  the hall footprint by ~0.4-0.5 m on both sides.
- Prior discrepancy fixed? Yes — tower windows added and brick
  foundation/louvers/cross are no longer blue-grey; paired/triple
  windows, sill band, shed hood, open porch and chimney also landed.
  Remaining held reason is the incomplete connector/footprint, not the
  stage-3 defects.
- Regressions vs stage 3: None in the church (regular paired rhythm,
  cross retained, louvers less over-complicated than protruding boxes).
  Hall/connector addition is evidence-based (Section 7 cross-gabled
  hall, south connector), not complexity without evidence, though their
  sparse/blank walls are new weak elevations.
