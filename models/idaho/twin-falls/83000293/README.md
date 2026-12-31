---
nrhp_ref: '83000293'
name: Bowlby, T. P., Barn
state: idaho
county: twin-falls
city: Buhl
address: NE of Buhl
gers_id: c6371020-e2de-4845-b3ab-89dcf9db8e6f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.70549875
lat: 42.622983
eave_height_m: 4.1
total_height_m: 14.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000293
sculpt: sculpt.py
anchor:
  lon: -114.70549875
  lat: 42.622983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fc523f6f2aad5cc008c89750c14f4540cdcea2772aad5cc02fa2ed98ba4f45402fdb4e5b23ad5cc0be2ec37fba4f454077a1b94e23ad5cc097546d37c14f4540fc523f6f2aad5cc008c89750c14f4540
  bbox:
  - -114.705717
  - 42.622879
  - -114.70528
  - 42.623087
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000293 — Bowlby, T. P., Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

T. P. Bowlby Barn: rectangular two-story balloon-frame gambrel, 13.5ft concrete walls, 70ft wide x 110ft long x ~45ft tall, shingled gambrel to edge of concrete walls extending 1ft above first floor, white-painted gable siding/bargeboards/eaves. South facade 12 six-light casements + sliding-door entrance; north same plus extra sliding door. West gable two windows near apex, four first-floor, centre sliding door plus two at corners; east gable five first-floor windows, sliding door southeast corner. Molded filigreed ventilator tops roof. Photo from southwest.

## Match decision

Chosen c6371020 v4 score90 point-in-footprint area806.6m2 35.6x22.7m vs documented 33.5x21.3m/715m2, close incl eaves.
Anchor = footprint ring vertex-mean (-114.70549875, 42.622983), never the NRHP point
(-114.70552205699994, 42.62299027600005).
Overture 2026-12-16.0, GERS c6371020-e2de-4845-b3ab-89dcf9db8e6f v4, score 90.0,
dist 0.0m, area 806.6m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 21.3x33.5 m model on footprint axes
   (u/front width at -90.5°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Lowered to documented ~45 ft ridge (13.7 m); smooth shingled gambrel to the concrete-wall edge, distinct 13.5 ft concrete lower walls; 12 casements + sliding doors each long side regular and flush (doors displace casements at their bays); west/east gable counts as documented; larger molded ventilator centred (top 14.75 m). Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; documented 70x110 ft plan fits the matched footprint.

Heights eave 4.1 m / total 14.75 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.9, 0.87, 0.8, 1], roof [0.4, 0.37, 0.34, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Concrete lower walls via trim band; ventilator plain cyl+cone (not statue). Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/2/2/3/4 = 2.80. Largest discrepancy: Huge barn height/openings wrong; concrete walls and ventilator not legible. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; documented 70x110 ft plan fits the matched footprint.

## Fix round (stage 6, 2026-12-31)

Height lowered to documented ~45 ft: total 13.72 m (was 14.75 m), ridge 12.55 m, filigreed ventilator enlarged on the ridge; true two-slope flared gambrel (steep lower ~56 deg to mid 8.6 m, inset 2.6 m, shallow upper); twelve casements per long side restored in a regular bank with sliding doors clear at the corners.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
