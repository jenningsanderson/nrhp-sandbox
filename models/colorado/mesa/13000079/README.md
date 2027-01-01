---
nrhp_ref: 13000079
name: Stranges Grocery
state: colorado
county: mesa
city: Grand Junction
address: 226 Pitkin Ave.
gers_id: 1c0fb2da-b501-425d-8b05-3c80b7eaafa3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.568813725
lat: 39.064646124999996
eave_height_m: 6.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000079
sculpt: sculpt.py
anchor:
  lon: -108.568813725
  lat: 39.064646124999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000964627A666245BC0435376FA41884340E33F93B366245BC02F466E97478843403755F7C866245BC09A86979647884340967439CA66245BC0E7374C3448884340F448282268245BC0AB7BBF2C488843409529E62068245BC05ECA0A8F47884340547F733568245BC0CA0A348E478843400686072868245BC0DE173CF141884340964627A666245BC0435376FA41884340
  bbox:
  - -108.5688604
  - 39.0645124
  - -108.5687652
  - 39.0647035
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000079 — Stranges Grocery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF not digitized (text-only): two-story rusticated random ashlar stone grocery 25x75ft low front-gable behind stone parapet south, three stone arches main level center glazed double doors arched transom, Italianate/Romanesque second windows.

## Match decision

score39 dist1m margin7; 166m2 vs 25x75ft 174m2 excellent.
Chosen GERS `1c0fb2da-b501-425d-8b05-3c80b7eaafa3` v2, score 39.4, dist 0.6 m,
area 166 m², margin 7.3, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.508200168609619, name None, evidence ['dist 0.6m'].
Anchor = footprint ring vertex-mean (-108.568813725, 39.064646124999996), never the NRHP point [-108.56886659699995, 39.06465073100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.0×8.0 m block (u at -89.2°, front +v), falsefront roof, 2 stories.
2. Openings/features: 3 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 8.2 m — Overture 5.51m below eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 13000079 Stranges Grocery (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/3/3.5/4 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: three stone arches present but clustered/irregular on end wall; stone parapet and low front-gable geometry distorted vs text
footprintProblem: none
