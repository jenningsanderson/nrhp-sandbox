---
nrhp_ref: '93000654'
name: Dau, William C. and Hertha, House
state: iowa
county: Kossuth
city: Algona
address: 315 S. Dodge St.
gers_id: 45adab23-aff2-468f-b54d-6ed92cdd5b05
overture_version: 4
status: held
held_reason: "mean below pass bar: two-tier massing now reads, but upper roof caps as low pyramid vs flat fascia roof in Photos 23-26, curved dining wall/round window weak in render, window bands oversize white grids vs narrow casements/glass block"
lon: -94.23646827
lat: 43.06611766
eave_height_m: 6.35
total_height_m: 6.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000654
sculpt: sculpt.py
anchor:
  lon: -94.23646827
  lat: 43.06611766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000e934c126218f57c0707b82c47688454060adda35218f57c09fcbd424788845401ecf1db3228f57c0c91c700278884540ee3378a9228f57c04c8bfa247788454035536bab238f57c005977d0d77884540e842f68b238f57c0fac6212c74884540665309aa218f57c0ca709758748845406c860ac4218f57c08ec23fb676884540e934c126218f57c0707b82c476884540
  bbox: [-94.2365521, 43.0660453, -94.2363984, 43.0661665]
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "mean below pass bar: two-tier massing now reads, but upper roof caps as low pyramid vs flat fascia roof in Photos 23-26, curved dining wall/round window weak in render, window bands oversize white grids vs narrow casements/glass block"
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000654 - Dau, William C. and Hertha, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself
(final clean script = stage 5). Rounds `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (= candidate, judge-fix round; no stage 4, judge gate). `render.png` via `pipeline/render_gltf_png.py`,
compared with nomination photos. No generic generator, no photo textures.
Status: **held** (independent judge 2026-12-31, mean 2.70, HELD; see JUDGE.md). Index/county README are the coordinator's;
not touched here. Nomination PDFs cache-first from NPS npgallery
(sequential, no 429); Section 7 read, photos viewed as noted.

## Evidence
Section 7: 1937 two-story Art Moderne/International, tan brick veneer with horizontal brown lines, flat roof metal fascia, irregular plan, curved exterior wall/cylindrical dining room, glass-block bands, round windows, corner-turning window bands, pipe balustrade, orange door. Photos PDF viewed, mostly interior (curved dining room, glass-block stair wall). Mapillary not used.

## Footprint / match
none - point-in-footprint (score 90); irregular outline modelled as-is, curved dining-room wall approximated inside SE corner.

## Stages
1 irregular prism+flat roofs+curved SE wall+fascia; 2 door, glass-block bands, round window, window bands, curved panels, balustrade; 3 brown brick lines, foundation.

## Gaps
Exterior photo coverage thin; opening placement partly inferred from Section 7 - judge should weight accordingly.

## Judge
Independent judge (did not sculpt) 2026-12-31: mean 2.70 (massing 2.5, openings 2.5, features 2.5, materials 3.0, footprint 3.0), verdict HELD, status held. footprint_problem checked: CHECKED minor: point-in-footprint 45adab23-aff2-468f-b54d-6ed92cdd5b05 (score 90); irregular outline modelled as-is, curved dining-room wall approximated inside SE corner, lower garage/dining roofs not separated within outline. No identity conflict. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Re-massed from the main/second-floor plans (Text PDF pp.13-14): lower
one-storey volume (3.25 m roof) over the whole irregular footprint -- NE
garage with west overhead door, west cylindrical dining room (enlarged,
flush with the west outline, curved glass panels) and south entry -- with
the two-storey main block set back inside it, instead of a uniform
two-storey prism. Metal fascia, brown brick lines and foundation now follow
both plans edge by edge, tight to the wall (no floating rectangular bands
or corner gaps). Window/glass-block bands rebuilt as regular small-panel
grids, including an SE corner-turning band; pipe balustrade removed (railing
over the dining roof was never installed). Saved `rounds/stage-5.gltf`
(= candidate), re-rendered `render.png`. Status remains **held** pending
independent re-judge; quality scores unchanged.
