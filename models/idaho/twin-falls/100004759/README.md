---
nrhp_ref: '100004759'
name: Rogerson School
state: idaho
county: twin-falls
city: Rogerson
address: 2291 East 1510 North
gers_id: 4818adbc-6ae0-4b98-8ffa-9a0e74228449
overture_version: 4
status: finished
held_reason: null
lon: -114.595765
lat: 42.2164958
eave_height_m: 4.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004759
sculpt: sculpt.py
anchor:
  lon: -114.595765
  lat: 42.2164958
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000030f5f3a622a65cc0eb0d08beb31b4540c05f27501fa65cc05d8132d7b31b4540cc9717601fa65cc0bfaac486b81b45403c2de4b622a65cc04e379a6db81b454030f5f3a622a65cc0eb0d08beb31b4540
  bbox:
  - -114.5958688
  - 42.2164228
  - -114.5956612
  - 42.2165688
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004759 — Rogerson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1914 Rogerson School: one-story Craftsman, 48ft E-W x 46ft N-S, cross-gable: primary gable E-W at back 2/3 (classrooms), smaller gable projecting north with primary entrance, concrete foundation, narrow clapboard, corner boards, stained shingles in gable ends above belt courses, deep eaves, knee-brace brackets, notched bargeboards. Cupola straddling ridge toward north: clapboard base, louvred top, pyramid roof; brick chimney west of ridge behind cupola. Front: offset double door, 20-light window above, three six-over-one + pair nine-over-one east, single nine-over-one west shed extension, 8ft shed-roofed front extensions stepped back 2ft. East/west banks of six fixed windows with nine-light hoppers; rear blank. Photos embedded in Text PDF (Photos PDF is placeholder PNG); front photo viewed.

## Match decision

Chosen 4818adbc v4 score90 point-in-footprint area265.7m2 16.8x15.8m at 2291 E 1510 N; documented 48x46ft=14.6x14.0m modelled inside footprint incl eaves.
Anchor = footprint ring vertex-mean (-114.595765, 42.2164958), never the NRHP point
(-114.59575699999999, 42.21649200000007).
Overture 2026-12-16.0, GERS 4818adbc-6ae0-4b98-8ffa-9a0e74228449 v4, score 90.0,
dist 0.0m, area 265.7m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 14.6x14.0 m model on footprint axes
   (u/front width at 1.1°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Clean cross-gable: E-W rear gable + smaller north entrance gable, deep eaves, stained-shingle (roof-mat) gable ends above belt course, knee-brace blocks at gable corners/peak; cupola straddling the front ridge toward the north with clapboard base, dark louvred top and pyramid roof; documented front counts (offset double door, 20-light window above, three + pair sash with transom bands, single west-extension sash, east extension blank) and six-window side banks with hopper bands flush and regular; rear blank as documented. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; documented 48x46 ft plan fits the matched footprint.

Heights eave 4.0 m / total 8.7 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.9, 0.87, 0.8, 1], roof [0.38, 0.36, 0.34, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Boarded/plywood openings modelled as dark sash per documented counts; shingle gables via trim band (palette limit). Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/2.5/2.5/3/4 = 3.00. Largest discrepancy: Cross-gable/cupola form messy; front entrance and window banks unreadable. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; documented 48x46 ft plan fits the matched footprint.

## Fix round (stage 6, 2026-12-31)

Cross-gable overhangs trimmed, dark stained-shingle gable ends given belt courses on both gables, 20-light front window given plain mullions, offset door and six-window side banks now read as regular sash. Cupola retained.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
