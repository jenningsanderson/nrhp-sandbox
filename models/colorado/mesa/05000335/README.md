---
nrhp_ref: 1310941
name: Cayton Guard Station
state: colorado
county: mesa
city: Silt
address: Forest Service Road 814.1
gers_id: cd38f7cc-9f32-42b4-b832-5cdb9228a49d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.56474349999999
lat: 39.305623
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000335
sculpt: sculpt.py
anchor:
  lon: -107.56474349999999
  lat: 39.305623
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000359886E123E45AC0D3BCE3141DA74340359886E123E45AC0F52A323A20A7434040F850A225E45AC0F52A323A20A7434040F850A225E45AC0D3BCE3141DA74340359886E123E45AC0D3BCE3141DA74340
  bbox:
  - -107.564797
  - 39.305575
  - -107.56469
  - 39.305671
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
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

# 05000335 — Cayton Guard Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photo 1 landscape, building not visible)

Section 7 read, Photo 1 landscape only: Pioneer Log guard station stone/concrete foundation log walls wood roof, Rustic forest service cabin porch chimney.

## Match decision

score34 dist6m only candidate; 98m2.
Chosen GERS `cd38f7cc-9f32-42b4-b832-5cdb9228a49d` v4, score 34.4, dist 5.6 m,
area 98 m², margin 34.4, sources Microsoft ML Buildings, Overture height None, name None, evidence ['dist 5.6m'].
Anchor = footprint ring vertex-mean (-107.56474349999999, 39.305623), never the NRHP point [-107.56486163799997, 39.30559929400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.6×9.2 m block (u at 90.0°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.2 m / total 5.6 m — one-story log form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 05000335 Cayton Guard Station (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos (photo 1 landscape overview)); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/4 = 3.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: log guard station gable/porch/chimney match text; windows oversized and log coursing palette-only, photo does not show building clearly
footprintProblem: none
