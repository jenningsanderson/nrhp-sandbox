---
nrhp_ref: '78001049'
name: Nuart Theater
state: idaho
county: bingham
city: Blackfoot
address: 195 N. Broadway
gers_id: d591de8c-dcc1-42f0-8112-3916029496ae
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.344931925
lat: 43.190795625
eave_height_m: 9.4
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001049
sculpt: sculpt.py
anchor:
  lon: -112.344931925
  lat: 43.190795625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e2db059417165cc04b68dce56c9845404ad05fe811165cc0cc457c27669845408d1079260f165cc0c98ff8156b984540ef7b8ad214165cc0b4f281d371984540e2db059417165cc04b68dce56c984540
  bbox:
  - -112.3451891
  - 43.1906175
  - -112.3446747
  - 43.1909737
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001049 — Nuart Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nuart Theater: two-story brick Moderne movie theater, terra cotta ornament, three bays, centre bay with ticket booth/entries/marquee, flanking store/office bays with obscure-glass transoms, second story brick/terra-cotta ornament with two opalescent windows centre, four major pilasters + minor pilasters, patterned brickwork panels (herringbone/basketweave), terra cotta plaques. Photo front from east: stepped parapet with checker terra cotta, script sign (lettering not modelled), marquee.

## Match decision

Top candidate score 90 point-in-footprint, area 777.8m2, 36.3x21.5m in footprint axes (facade + auditorium depth). Rejected neighbours 30m+.
Match confidence: high. Chosen GERS d591de8c-dcc1-42f0-8112-3916029496ae v1, score 90.0, dist 0.0m, area 777.8m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.344931925, 43.190795625), never the NRHP point [-112.34479441099995, 43.190763107000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.3x21.5 m model on footprint axes (u at 141.0°, centre offset 0.0,-0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 9.4 m / total 10.0 m from nomination form, documented dimensions and photo proportion.
Wall [0.42, 0.24, 0.2, 1], roof [0.45, 0.45, 0.46, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. facade reoriented to short theater front, stepped checker terra-cotta parapet, three bays/four pilasters, patterned panels, opalescent centre windows, marquee/ticket booth/storefront transoms, dark brick. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Slab reduced: tall front block with lower, narrower auditorium behind (side sash seated on inset auditorium walls, front-only belt course); marquee/ticket booth enlarged to theatre scale; stepped checker parapet and major pilasters boldened. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 78001049 Nuart Theater

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/2/3 = 2.2
Verdict: HELD
Largest discrepancy: Overscaled plain slab box; stepped checker terra-cotta parapet, three-bay Moderne facade, marquee/ticket booth and patterned brickwork essentially absent
footprintProblem: none

Footprint is point-in-footprint but the 41.9x39.8m bbox model reads as a warehouse, not a two-story theater front. Facade openings are sparse X shapes, marquee is a token flap, materials beige instead of dark brick/terra cotta.

Final scores: 2/2/3/3/3 = 2.6
Verdict: HELD
Largest discrepancy: Marquee/ticket booth/stepped checker parapet now present vs stage-3, but token-sized on overscaled 42x40m blank slab; three-bay Moderne facade/patterned brickwork barely read
footprintProblem: none

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Tall front block/lower auditorium and larger marquee/checker parapet improved vs stage-5, but facade bays incomplete, marquee still small and auditorium a blank overscaled slab
footprintProblem: none
