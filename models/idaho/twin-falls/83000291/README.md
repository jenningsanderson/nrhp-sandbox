---
nrhp_ref: '83000291'
name: Maxwell, Art and Frieda, Barn
state: idaho
county: twin-falls
city: Buhl
address: SE of Buhl
gers_id: bbe4302d-6700-47e9-9946-395bf594df6b
overture_version: 4
status: finished
held_reason: null
lon: -114.710947
lat: 42.59058975
eave_height_m: 4.4
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000291
sculpt: sculpt.py
anchor:
  lon: -114.710947
  lat: 42.59058975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000001a777f17ead5cc07b4ca4349b4b45403b71395e81ad5cc0abd0402c9b4b45403b71395e81ad5cc0bf0b5bb3954b454001a777f17ead5cc0bf0b5bb3954b454001a777f17ead5cc07b4ca4349b4b4540
  bbox:
  - -114.711021
  - 42.590506
  - -114.710873
  - 42.590674
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 83000291 — Maxwell, Art and Frieda, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Art and Frieda Maxwell Barn: rectangular two-story balloon-frame, flared gambrel shingled roof, nine-foot concrete foundation, 62ft long x 40ft wide x 36ft high, weathered siding with mustard-yellow paint. West facade three small fixed + three four-over-four sash + three sliding doors, three shed dormers with six-over-six sash in roof; east same with two doors. South gable pointed hay hood over sliding hay door, two fixed windows each side, four first-floor windows. North gable concrete silo centre, two windows each side. Photo from southeast.

## Match decision

Chosen bbe4302d v4 score19.3 dist20.7m area224.6m2 18.6x12.1m, nearest defensible <=25m and documented 62x40ft=18.9x12.2m/230m2 fits almost exactly. Rejected smaller 77-97m2 neighbours.
Anchor = footprint ring vertex-mean (-114.710947, 42.59058975), never the NRHP point
(-114.71086518299995, 42.59031862000006).
Overture 2026-12-16.0, GERS bbe4302d-6700-47e9-9946-395bf594df6b v4, score 19.3,
dist 20.7m, area 224.6m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 12.2x18.9 m model on footprint axes
   (u/front width at 180.0°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Smooth flared gambrel (single-quad slopes, closed ends), 9 ft concrete foundation band distinct; three shed dormers per side as solid boxes with flush sash; documented west (3 sliding doors) / east (2 doors) counts with fixed+sash windows flush; south pointed hay hood over sliding hay door; silo centred north with flanking windows. Ridge 11.0 m (36 ft). Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; documented 62x40 ft barn fits the matched footprint almost exactly.

Heights eave 4.4 m / total 11.9 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.66, 0.58, 0.42, 1], roof [0.42, 0.38, 0.34, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Silo height from photo proportion; dormers documented three per side. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/2/2.5/3.5/4 = 3.00. Largest discrepancy: Gambrel zigzag flare and slit/floating openings; dormers/hay hood weak. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; documented 62x40 ft barn fits the matched footprint almost exactly.

## Fix round (stage 6, 2026-12-31)

True two-slope flared gambrel: steep lower slope (~59 deg, eave 4.4 to mid 7.6 m, inset 1.6 m) and shallower upper slope to ridge 10.9 m (36 ft documented); three shed dormers per side reseated on the lower slope with roofs meeting the upper slope and pale frames; hay hood/door framed in trim.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
