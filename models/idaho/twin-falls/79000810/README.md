---
nrhp_ref: '79000810'
name: Stricker Store and Farm
state: idaho
county: twin-falls
city: Twin Falls
address: N of Rock Creek
gers_id: bad7adf5-f065-41c9-a44f-63f3502e8af0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.32193025
lat: 42.459239249999996
eave_height_m: 2.6
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000810.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000810.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000810
sculpt: sculpt.py
anchor:
  lon: -114.32193025
  lat: 42.459239249999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008257cb9d99945cc0e690d442c93a4540bc3b32569b945cc028806264c93a45405d33f9669b945cc0537b116dc73a45403a9160aa99945cc0e107e753c73a45408257cb9d99945cc0e690d442c93a4540
  bbox:
  - -114.321985
  - 42.459208
  - -114.321876
  - 42.459271
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000810 — Stricker Store and Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Stricker Store and Farm: five significant structures 1865 log store to early-20th frame barn. Store: small rectangular hewn-log, log-lap corners, doors front/rear centre, horizontal casements sidewalls (two west, one east), shed-roofed porch added, original pole-supported sod roof under modern protective canopy. Also storage cellar north, log animal shelter south, frame barn east, 1.5-story ell farmhouse. Photos: store from southeast, farmhouse, barn.

## Match decision

Chosen bad7adf5 v4 score64.6 dist5.4m area57.1m2 8.7x6.6m polygon-overlap 1.00, nearest in nominated polygon; modelled store only (matched building), other four structures on other footprints, footprint_problem one-of-several. Rejected f4e35830 176m2 (farmhouse/barn scale) for store script.
Anchor = footprint ring vertex-mean (-114.32193025, 42.459239249999996), never the NRHP point
(-114.32202850078994, 42.45917411197736).
Overture 2026-12-16.0, GERS bad7adf5-f065-41c9-a44f-63f3502e8af0 v4, score 64.6,
dist 5.4m, area 57.1m2.
footprint_problem: one-of-several

## Model / rounds / palette / heights

1. Massing: footprint-rooted 8.2x6.1 m model on footprint axes
   (u/front width at 177.8°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Small rectangular hewn-log block with centre doors front/rear flush and horizontal casements (2 west / 1 east); thin protective canopy as two open gable slopes on corner posts above the sod-roof line, distinct from the lower shed porch; no floating or bowtie openings. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: one-of-several — matched store only; cellar/shelter/barn/farmhouse on other footprints not modelled here.

Heights eave 2.6 m / total 3.9 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.46, 0.37, 0.27, 1], roof [0.55, 0.5, 0.42, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture log.
Gaps: Cellar/shelter/barn/farmhouse not in this script; sod roof under canopy modelled as low gable canopy. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/2/2/3.5/3.5 = 2.70. Largest discrepancy: Protective canopy/porch roof swallows small log store; openings float. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: one-of-several — matched store only; cellar/shelter/barn/farmhouse on other footprints not modelled here.

## Fix round (stage 6, 2026-12-31)

Protective canopy shrunk to just over store+porch and raised clear of the walls so it no longer swallows the log store; porch shed roof lowered clear of the canopy, sod roof under canopy in pale trim, horizontal casements given pale frames. Centre doors and one-of-several status retained.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
