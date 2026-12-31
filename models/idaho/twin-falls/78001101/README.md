---
nrhp_ref: '78001101'
name: Smith, C. Harvey, House
state: idaho
county: twin-falls
city: Twin Falls
address: 255 4th Ave., E.
gers_id: bcf1b57a-9ba2-4039-9ec2-75b1cc884014
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.464918475
lat: 42.55646485
eave_height_m: 5.0
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001101
sculpt: sculpt.py
anchor:
  lon: -114.464918475
  lat: 42.55646485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004ad1cabdc09d5cc03a75e5b33c47454007d968efc29d5cc036aa78c839474540cd9541b5c19d5cc066aa16c737474540452e3883bf9d5cc06b7583b23a4745404ad1cabdc09d5cc03a75e5b33c474540
  bbox:
  - -114.4650229
  - 42.5563897
  - -114.464814
  - 42.55654
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001101 — Smith, C. Harvey, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

C. Harvey Smith House, 255 4th Ave E: two-story brick-and-clapboard Georgian Revival, white-painted brick first story, gabled clapboard second story separated by modillioned cornice, stone quoins, stone sills/lintels, four clapboard gables with modillions, front gable modified Palladian window, front porch with Ionic columns (enclosed). Photo: steep front gable, Palladian window, full porch, side gable dormer, chimney.

## Match decision

Chosen bcf1b57a v4 score34.0 dist6.0m area134.8m2 14.8x9.1m, nearest of three identical-area houses in a row (0da26680 dist9.2, 8ae5cf59 dist20.1) on 4th Ave E, assumptive nearest <=25m; margin only 3.2 so footprint_problem unsure-match.
Anchor = footprint ring vertex-mean (-114.464918475, 42.55646485), never the NRHP point
(-114.46508192999994, 42.556419006000056).
Overture 2026-12-16.0, GERS bcf1b57a-9ba2-4039-9ec2-75b1cc884014 v4, score 34.0,
dist 6.0m, area 134.8m2.
footprint_problem: unsure-match

## Model / rounds / palette / heights

1. Massing: footprint-rooted 13.8x8.6 m model on footprint axes
   (u/front width at 41.9°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Rebuilt two-storey: white-painted brick first story, clapboard second story under cross gables (four gable ends), modillioned cornice band with modillion blocks, corner quoin blocks, stone-frame sash; modified Palladian window at correct scale in the front gable (rectangular centre + sidelights + arched transom, no oversize fan); enclosed Ionic-column porch with glazed panels; side/rear fenestration both floors. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: unsure-match — cap stands; nearest of three identical-area houses on 4th Ave E, address identity still to verify.

Heights eave 5.0 m / total 7.3 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.92, 0.9, 0.85, 1], roof [0.38, 0.36, 0.34, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture brick.
Gaps: Identical neighbouring footprints; address-side verification advised. Porch enclosure modelled open columns per original. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/2.5/2.5/3/2.5 = 2.60. Largest discrepancy: Identity unproven among identical houses; Palladian window and two-story form wrong. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: unsure-match — cap stands; nearest of three identical-area houses on 4th Ave E, address identity still to verify.

## Fix round (stage 6, 2026-12-31)

Four huge porch panes replaced by eight paired sash between the Ionic columns over a low enclosed-porch panel, with column capitals; modillion cornice band and stone quoins in trim so brick first story / clapboard second story / cornice differentiate; roof overhangs trimmed. Match remains unsure (identical-area row); cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
