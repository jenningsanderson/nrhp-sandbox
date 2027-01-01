---
nrhp_ref: 72000275
name: Jaffa Opera House
state: colorado
county: las-animas
city: Trinidad
address: 100-116 W. Main St.
gers_id: 5a4d4602-5a36-43e2-a28c-5deb3e86ae54
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.50578279999999
lat: 37.168191325
eave_height_m: 10.5
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000275
sculpt: sculpt.py
anchor:
  lon: -104.50578279999999
  lat: 37.168191325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000B2086A9D5D205AC011C7BAB88D9542405078BFC062205AC0BA032B3D89954240DB673AE05F205AC0B2310ADD809542403DF8E4BC5A205AC09EB4705985954240B2086A9D5D205AC011C7BAB88D954240
  bbox:
  - -104.5060274
  - 37.1679951
  - -104.5055382
  - 37.1683875
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000275 — Jaffa Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF interior engraving only)

Nomination read + interior engraving viewed (no exterior photo): two-story brick+sandstone rectangular High Victorian Italianate opera house, front cut sandstone plain brick side/rear, commercial storefronts below hall above.

## Match decision

score90 point-in margin58; 1026m2/32x32m opera+commercial block, duplicate 959m2 adjacent rejected.
Chosen GERS `5a4d4602-5a36-43e2-a28c-5deb3e86ae54` v2, score 90.0, dist 0.0 m,
area 1026 m², margin 58.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 12.868935585021973, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-104.50578279999999, 37.168191325), never the NRHP point [-104.50582539399994, 37.168069615000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.4×31.7 m block (u at -61.1°, front +v), flat roof, 2 stories.
2. Openings/features: 6 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 10.5 m / total 11.4 m — Overture 12.87m; eave 10.5 parapet 11.4.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 72000275 Jaffa Opera House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+interior engraving — no exterior photo); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2/3.5/4 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: storefronts-below/hall-above Italianate front hierarchy not legible in plain flat-roof block; judged against text only for exterior
footprintProblem: none
