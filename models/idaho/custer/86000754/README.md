---
nrhp_ref: '86000754'
name: Day, Ivan W., House
state: idaho
county: custer
city: Stanley
address: Boise Meridian
gers_id: ef7bac29-83fe-436c-87e7-421a3188c214
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.9521254
lat: 44.26764576666667
eave_height_m: 2.9
total_height_m: 5.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000754
sculpt: sculpt.py
anchor:
  lon: -114.9521254
  lat: 44.26764576666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000799bedc0efbc5cc061246a58422246406d324f53f0bc5cc0738f5b8242224640675b7281f0bc5cc03ec450984122464092b245d2eebc5cc008556af6402246403881e9b4eebc5cc073eb7fca4222464038ac5f9fefbc5cc08484831843224640799bedc0efbc5cc061246a5842224640
  bbox:
  - -114.9521793
  - 44.2676075
  - -114.9520695
  - 44.2676726
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000754 — Day, Ivan W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Ivan W. Day House / Doc Day Cabin ca.1936: 1.5-story peeled horizontal round timbers, square notching, concrete daub, L-plan, tar-papered gable roof with shed dormers front and rear, shed-roofed kitchen attached offset on north side, single-pane windows in continuous bands of two to four sections with wood-slab frames, large mortared stone chimney on east wall to about roof peak. Photo from south: steep front gable with four-light band, cross wing left with shed dormer, stone chimney right.

## Match decision

Chosen ef7bac29 v1 dist71.6m area40.1m2 8.5x6.1m named 'Doc Day Cabin' — exact common-name identity, only candidate. Footprint smaller than L-plan house in photo, modelled within it, footprint_problem too-small.
Anchor = footprint ring vertex-mean (-114.9521254, 44.26764576666667), never the NRHP point
(-114.95217101599997, 44.268319304000045).
Overture 2026-12-16.0, GERS ef7bac29-83fe-436c-87e7-421a3188c214 v1, score 0.0,
dist 71.6m, area 40.1m2.
footprint_problem: too-small

## Model / rounds / palette / heights

1. Massing: footprint-rooted 6.0x8.4 m model on footprint axes
   (u/front width at 75.4°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Clean L-plan: steep front-gable main block with four-light front band and upper pair, cross wing with its own gable, shed dormers front and rear as solid boxes with flush sash, continuous window bands flush to walls, mortared-stone chimney tight to the east wall rising to about the peak (5.65 m), north shed kitchen offset at the rear. Intersecting-roof collisions, triangular dormer holes and the detached pale chimney tower removed. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: too-small — cap stands; L-plan extents compressed to the named 40 m2 footprint, documented as compressed.

Heights eave 2.9 m / total 5.65 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.4, 0.31, 0.22, 1], roof [0.32, 0.3, 0.28, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture log.
Gaps: NRHP point offset 71.6m from named footprint; L extents compressed to footprint. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2/2/2/3/2.5 = 2.30. Largest discrepancy: Intersecting roofs and oversize detached-looking stone chimney destroy L-plan legibility. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: too-small — cap stands; L-plan extents compressed to the named 40 m2 footprint, documented as compressed.

## Fix round (stage 6, 2026-12-31)

Roof massing rebuilt cleanly: eave overhangs trimmed, shed dormers reseated on the cross-wing slopes with fronts flush at the eave wall (no floating canopy), four-light south band and upper pair given pale wood-slab frames so they read on the log wall, stone chimney now pale mortared stone (trim) tight to the east wall with dark cap instead of a dark tower. Footprint too-small cap stands; L-plan remains compressed to the named 40 m2 footprint.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
