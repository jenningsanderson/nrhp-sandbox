---
nrhp_ref: '70000657'
name: Fort Ashby
state: west-virginia
county: mineral
city: Fort Ashby
address: South St.
gers_id: f58c80d7-773a-4614-baad-d74d1c16fba6
overture_version: 4
status: finished
held_reason: null
lon: -78.76546185
lat: 39.505279200000004
eave_height_m: 3.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000657
anchor:
  lon: -78.76546185
  lat: 39.505279200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ea4207b8fbb053c07e9e5099acc0434031033a38fdb053c0712cde7eafc043400cc85eeffeb053c0ddbaf660adc04340c6072c6ffdb053c0ea2c697baac04340ea4207b8fbb053c07e9e5099acc04340
  bbox:
  - -78.76556
  - 39.5052027
  - -78.7653637
  - 39.5053557
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000657 — Fort Ashby

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Fort Ashby blockhouse/barracks 1755: 36 ft square hewn-log building, stone foundations, basement, first floor divided by central passage, one large second-story room, projecting second story long decayed, inside-centre chimney 16.5 ft wide, logs 8-9in thick 12-20in wide, dovetail corners, wrought-iron strap hinges. Photo: dark log gable front, centre door flanked by windows, small attic window, steep shingle gable, stone foundation.


## Match decision

Point-in-footprint score 90, 144.1 m2 12.6x11.5 m vs 36 ft (11 m) square; accepted.
Anchor = footprint ring vertex-mean (-78.76546185, 39.505279200000004),
never the NRHP point [-78.76547400399994, 39.505327503000046]. Footprint 144.1 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board-and-batten), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 8.2 m from nomination
description + photo proportion; Overture height 3.9875547885894775 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: upper story made flush with
lower walls (decayed projection no longer inset) and plan shrunk to
documented 36 ft square (11.0 m) within the too-big trace; log bands
clipped to the wall faces and continued across gables; chimney remodelled
as a stone mass along the ridge with cap (16.5 ft inside-centre chimney)
instead of a pale slab through the roof; dovetail corner blocks and
door strap hinges added. Second-story side openings verified against
text/front photo -- none evidenced, so none added; front door/flanking
windows/attic window unchanged. `rounds/stage-5.gltf` ==
`candidate.gltf`; `render.png` regenerated. Held pending re-judge; not
re-judged by fixer.

## Judge reviews

# JUDGE — 70000657 Fort Ashby

Independent judge (did not sculpt). Evidence: Section 7/photos (1755 hewn-log blockhouse/barracks, 36 ft square, stone foundation/basement, one large second-story room, projecting second story long decayed, inside-centre chimney 16.5 ft wide, dovetail corners; photo dark log gable front, centre door flanked by windows, small attic window, steep shingle gable); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Square log block with steep gable and inset upper story; decayed projection is shown inset rather than flush, and chimney slab breaks the roof crudely. |
| Openings/bays | 3.0 | Centre door flanked by windows and attic window match photo; no second-story side windows are modelled and side/rear pairs are assumed. |
| Features | 3.0 | Log bands and wide centre chimney present; bands float past the inset upper walls, dovetail corners/strap hinges absent, chimney is a plain pale slab. |
| Materials/color | 3.5 | Dark logs, dark shingle roof and stone base match photo; chimney too pale/blank. |
| Footprint fit | 3.5 | Point-in-footprint score 90, 144.1 m2 at 12.6x11.5 m vs documented 11 m square: about 19% oversize in area. |

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Chimney/upper story: 5 m pale slab through the roof and inset upper walls with floating log bands.

Specific fix instructions:
- Make upper story flush (decayed projection), clip log bands to wall faces, and model chimney as stone mass emerging at ridge.
- Verify second-story side openings from text/photos before adding any; keep front door/window/attic arrangement.
- Regression/detail: front bay rhythm correct; steep gable silhouette correct, no dormers invented.

footprintProblem: too-big

## Re-judge — stage 5 (independent, did not sculpt/fix)
Upper story is flush, plan is the documented 36 ft square, log bands are clipped and continued across gables, and dovetail blocks and strap hinges are present with the front door/window/attic arrangement unchanged and no unevidenced second-story openings added. Chimney still reads slab-like behind the ridge and dovetails are exaggerated, and the trace itself remains oversize, but the model now sits correctly inside it.
Final scores: 4.0/3.5/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Ridge chimney mass still reads as a dark slab rather than a stone stack.
footprintProblem: too-big
