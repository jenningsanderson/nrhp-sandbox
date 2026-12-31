---
nrhp_ref: '73000196'
name: Chandler Music Hall and Bethany Parish House
state: vermont
county: Orange
city: Randolph
address: 71 Main St.
gers_id: 0ee053c5-3aaa-4c54-aa63-3d8fb78c8a1e
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; West identity elevation
  now reads: entrance structure with two round arches flanking plaque recess, seven-window pavilion band,
  pediment round vent, parish canopy/plaque, regularised south nine-window rows, and ashlar concrete-block
  texture replacing brick. Remaining: merged oversize footprint (1084m2 vs documented 836m2) still caps
  footprint fit, the huge roof reads hipped rather than the photo gable form, pediment is stepped with
  dark trim outline, and entrance arches are solid grey.'
lon: -72.66554261538462
lat: 43.92572033846154
eave_height_m: 8.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000196
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; West identity
    elevation now reads: entrance structure with two round arches flanking plaque recess, seven-window
    pavilion band, pediment round vent, parish canopy/plaque, regularised south nine-window rows, and
    ashlar concrete-block texture replacing brick. Remaining: merged oversize footprint (1084m2 vs documented
    836m2) still caps footprint fit, the huge roof reads hipped rather than the photo gable form, pediment
    is stepped with dark trim outline, and entrance arches are solid grey.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: merged/oversize outline 1084m2 vs documented 90x100ft=836m2, includes adjacent massing;
  documented complex modelled inside, partition inferred
sculpt: sculpt.py
anchor:
  lon: -72.66554261538462
  lat: 43.92572033846154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000a1d56e60972a52c09ac129bd80f645400ad6dde19b2a52c0dd88dd2d7ff645408d13baa69b2a52c084b9ddcb7df64540751607e19b2a52c090c3bbb77df645404b83ec069b2a52c0aa8dfba078f6454099092bba9a2a52c04580d3bb78f64540102620819a2a52c0cf69166877f64540dfd1b5e5922a52c09217e30d7af64540254dcd2f942a52c058422dbc81f645405486167e952a52c0883c934781f645409c7a9395952a52c00b77d3d281f645407da367c4962a52c05febf76981f645406502d946972a52c0a0da858b81f64540a1d56e60972a52c09ac129bd80f64540
  bbox:
  - -72.6657643
  - 43.925519
  - -72.6652159
  - 43.9258369
publishable: false
---

# 73000196 — Chandler Music Hall and Bethany Parish House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
2.80/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

Chandler Music Hall (north block) + Bethany Parish House (south wing), single entity, two-story, ~90x100ft rectangular plan, rusticated concrete-block water table ~5ft, smooth concrete block above (Sec.7). West music-hall elevation: two-story central pavilion, one-story entrance structure with two round-arched entranceways flanking recess with plaque, slate entrance roof, band of seven square windows above, pediment with round louvered vent, recessed side bays with long round-arch windows. Parish house set back, single round-arch entrance with gable canopy, three rectangular windows + central long round-arch window, plaque. South parish elevation three rows of 9 windows, open wood belfry SW corner; north music-hall 5 recesses, 4 long round-arch windows. Photo 1 viewed (west+south).

## Match decision

named 'Chandler Music Hall and Gallery', point-in-footprint, score 107.3; Bethany Parish House candidate f889c581 (49.2m west) rejected as separate church/parish building west, parish wing is inside chosen merged outline; Kimball Library ca048fbe rejected (separate listing east). Anchor = footprint ring vertex-mean (-72.66554261538462, 43.92572033846154), never
the NRHP point (-72.66551443399999, 43.92574068700003).
Footprint problem: merged/oversize outline 1084m2 vs documented 90x100ft=836m2, includes adjacent massing; documented complex modelled inside, partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 8.4m,
   total 12.2m. Eave 8.4m, gable ridge 12.2m from photo proportions; Overture height 7.8m near eave. Documented plan 90x100ft modelled inside merged 1084m2 outline.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 258837, sha256 b77460b2357c0f4e514ef8faafd7d542a0585f28668955e8ce4b55591ec88705.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof
3.0, openings_bays 3.0, features 2.5,
materials_color 3.0, footprint_fit 2.5).
Largest discrepancy: West identity elevation is largely lost: two-story central pavilion, one-story entrance structure with two round-arched entranceways flanking plaque recess, band of seven square windows and pediment round vent do not read in render; parish-house setback, gable canopy and plaque are weak, south 9-window rows are irregular, and brick texture is used for smooth/rusticated concrete block. Merged oversize footprint drives the block.
Identity: confident (point-in-footprint, name-sim 0.69 'Chandler Music Hall and Gallery', score 107.3; parish/library candidates rejected). Footprint problem: merged/oversize outline 1084m2 vs documented 90x100ft=836m2, includes adjacent massing; documented complex modelled inside, partition inferred.

Stage-5 changes, addressing that discrepancy first: West identity elevation rebuilt: slate hipped roof on the one-story entrance structure, two enlarged round-arched entranceways flanking a recess with two small square windows and a framed plaque, seven square pavilion windows given recess frames and ornamental sash crosses, flush-board pediment (stepped) with louver-slatted round vent, recessed front bays with rusticated lower panels and framed long arch windows; parish-house setback joint, steep gable entrance canopy on columns, exaggerated flat arches and parish plaque; south elevation regularised to three rows of nine windows, north recesses framed (borders only); wall texture changed from brick to ashlar concrete block with lighter smooth-block colour, rusticated water table with coping and block joints, belfry rail.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (440064 bytes, sha256 707475bd04d737e5fc16d81b5d56eb3045a6208cee1ffb24b73864968e88ce9c).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
