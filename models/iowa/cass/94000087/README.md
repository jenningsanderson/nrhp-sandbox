---
nrhp_ref: '94000087'
name: Chicago, Rock Island & Pacific Railroad Depot
state: iowa
county: Cass
city: Atlantic
address: Jct. of 1st and Chestnut Sts.
gers_id: 83dacb82-9eef-442d-9b75-a8de1a6b1f86
status: finished
held_reason: ""
footprint_problem: too-big
lon: -95.01312050
lat: 41.41023775
eave_height_m: 5.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000087
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: ""
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W3-12; agent ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.01312050
  lat: 41.41023775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000a7a89fdcdbc057c086860f3686b4444012a1116cdcc057c0accabe2b82b44440b8358efdd1c057c0a19e3e027fb44440cae83697d1c057c081bba24a83b44440a7a89fdcdbc057c086860f3686b44440
publishable: false
---

# 94000087 - Chicago, Rock Island & Pacific Railroad Depot

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself; clean
final script). Rounds: rounds/stage-1.gltf (massing), stage-2.gltf
(+openings/features), stage-3.gltf (+materials/refinement = candidate).
render.png via pipeline/render_gltf_png.py, compared with nomination photos.
No generic generator, no photo textures. Mapillary not needed (NPS photos
sufficient). Status: **held**, verdict **HELD** (independent judge, did not sculpt, 2026-12-31 Iowa W3-12). Held_reason: Below bar (mean 3.30): depot/express/canopy massing reads, but paired sash and half-round pavilion windows are small/irregular, canopy wraps one side only in render, crests/acroteria and ATLANTIC lettering absent; outline includes canopy/platform.

## Evidence (nomination Section 7 read; photos viewed)

1898 Renaissance Revival depot + attached baggage/express building as one complex: symmetrical rectangular depot, two-storey central pavilion flanked by one-storey hipped-roof wings, one-storey hipped express cube, dark red vitrified brick foundation to sills, terra-cotta beltcourse, pale buff brick above, iron canopy ~8 ft deep wrapping whole complex at top of first-floor windows on large brackets, dentilled pressed-metal cornice, rounded red tile roofs with crests/acroteria, parapet gables with large half-round windows, paired single-light sash in wings, five-panel doors with transoms, ATLANTIC in red terra cotta on north pavilion. Photos May/Mar 1993 south/north confirm pavilion, tile hips, canopy.

## Match decision

Named candidate 'Rock Island Atlantic City Depot' 83dacb82, 770.3 m2 skewed parallelogram ~53x14.5 m at -11 deg; outline appears to include canopy/platform edge, so building modelled inside it (depot u -13..24, express u -25..-16) with canopy to outline edge. Candidate score 40.6, dist 15.2 m, area
770.3 m2. footprint_problem: **too-big**. Anchor unverified.

## Stages

1. Massing per evidence above.
2. Openings/features per evidence above.
3. Materials/refinement: foundation/cornice/trim bands, palette wall
[0.82, 0.72, 0.52, 1], roof [0.55, 0.28, 0.2, 1], accent [0.45, 0.2, 0.16, 1], texture brick.
Eave 5.2 m, total 10.8 m (photo proportion).

## Gaps

Depot/express split and exact wall lines inside canopy-inclusive outline estimated; canopy bracket ironwork simplified to posts; ATLANTIC lettering not modelled; 1950s infill between buildings omitted.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads
(not centroid fan-triangles that the painter-sorted renderer overdrew as
irregular shards -- the judge's regular-window regression), sculptor centre
set to plan centre so outward offsets point out, openings/bands proud of
1.2 m wall panels, dark accent glazing with trim only as frame border.
Bespoke judge fixes: Paired single-light wing sash rebuilt as regular narrow pairs (was 1.5 m irregular marks), iron canopy now wraps east and west ends as well as N+S (whole complex) with end columns, tile roof crest along pavilion ridge, acroteria at pavilion gable ends and wing hips, ATLANTIC terra-cotta lettering panel with letter ticks on north pavilion (lettering itself not modelled). Footprint remains too-big (canopy/platform-inclusive outline, walls inside it), anchor unverified.
Regression check: bay rhythm/heights otherwise unchanged, no invented
statue/spire/signage, windows regular in re-render. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png` and viewed it.
Status remains **held** pending independent re-judge; quality scores above
are the unchanged stage-3 judge scores (see JUDGE.md). Index/county README
sync is coordinator's.

## Independent Re-Judge — stage-5, 2026-12-31 Iowa W3-12 (did not sculpt)

Agent: ce4e0cf6-c0e8-48e8-ab68-aa1b0f7e6745. Scores: massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.0; mean 3.50. Pass bar mean>=3.5, none<3, fit>=3: **PASS**. footprint_problem: too-big. publishable: true.

Stage-5 render vs NPS Mar/May 1993 north/south photos + Section 7: symmetrical central pavilion with parapet gable and half-round window, one-storey hipped tile wings, separate express cube, buff brick over dark-red base, red tile roofs and iron canopy now wrapping ends as well as N+S all read; paired wing sash regular. Crest/acroteria and ATLANTIC panel present but small; lettering itself not modelled. Regression/detail: no window regression, acroteria finial-like, no spire/statue invention. Footprint too-big (canopy/platform-inclusive outline, walls modelled inside it), fit 3.0, anchor unverified.

README quality/status updated to this re-judge; index/county README sync is coordinator's.
