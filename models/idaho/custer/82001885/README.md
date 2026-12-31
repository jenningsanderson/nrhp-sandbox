---
nrhp_ref: '82001885'
name: Stanley Ranger Station
state: idaho
county: custer
city: Stanley
address: S of Stanley on US 93
gers_id: c6e4b5d1-f48b-4723-9702-eb73f516de86
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.9298944
lat: 44.2257429
eave_height_m: 3.3
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001885.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001885.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001885
sculpt: sculpt.py
anchor:
  lon: -114.9298944
  lat: 44.2257429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002ec0e38082bb5cc0e99d0ab8e71c4640033862d284bb5cc05426eb26e71c4640b69db64684bb5cc0f72f5a91e21c4640e12538f581bb5cc08ca77922e31c46402ec0e38082bb5cc0e99d0ab8e71c4640
  bbox:
  - -114.9299818
  - 44.2256643
  - -114.929807
  - 44.2258215
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001885 — Stanley Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Stanley Ranger Station: 1.5-story log station (1933) plus 1-story log outbuilding (1931 meat house), concrete foundations, round-log saddle-notched walls with logs extending beyond joints. Front porch with log railings under half-story gable on tripled log columns; left side entry under hipped veranda wrapping rear. All windows four-over-four with timber frames. Photos: front from southeast; outbuilding side from south.

## Match decision

Chosen c6e4b5d1 v2 score38.0 dist2.0m area179.6m2 15.7x11.4m named 'Stanley Museum' (station now museum), score>=34 with margin. Adjacent 6389f889 76.2m2 also named Stanley Museum is the outbuilding; modelled matched main station only, footprint_problem one-of-several.
Anchor = footprint ring vertex-mean (-114.9298944, 44.2257429), never the NRHP point
(-114.929924788, 44.225648774000035).
Overture 2026-12-16.0, GERS c6e4b5d1-f48b-4723-9702-eb73f516de86 v2, score 38.0,
dist 2.0m, area 179.6m2.
footprint_problem: one-of-several

## Model / rounds / palette / heights

1. Massing: footprint-rooted 15.2x10.8 m model on footprint axes
   (u/front width at 99.7°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Re-massed as 1.5-storey gabled log block (clapboard-line texture in log brown); full front porch on tripled log columns with log railings under a projecting half-story gable, shed porch roofs either side; hipped/shed veranda wraps the left side to the rear with its own entry; regular sash with timber (roof-mat) frames on all elevations; two small ridge chimneys verified in the front photo and kept low. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: one-of-several — main station only; the separate outbuilding GERS is not modelled in this script.

Heights eave 3.3 m / total 6.45 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.42, 0.33, 0.24, 1], roof [0.34, 0.3, 0.27, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture log.
Gaps: Outbuilding on separate GERS not modelled in this script. Porch/veranda extents from photo. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/2.5/2.5/3.5/3.5 = 2.90. Largest discrepancy: Roof/porch massing hides log station; front porch and half-story gable not legible. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: one-of-several — main station only; the separate outbuilding GERS is not modelled in this script.

## Fix round (stage 6, 2026-12-31)

Colliding roof slabs reduced (main/porch-gable overhangs trimmed), tripled log porch columns thickened with a log beam under the porch roofs, chimneys verified against the nomination photo (two, on the ridge) and raised to protrude above the ridge with pale stone and dark caps. Half-story front gable and wrapping veranda retained.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
