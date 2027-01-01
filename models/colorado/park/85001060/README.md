---
nrhp_ref: 85001060
name: Tarryall School
state: colorado
county: park
city: Tarryall
address: 31000 County Rd.
gers_id: 70fffbaa-7e08-4418-adf8-1fc5ec5cad98
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.474337575
lat: 39.120329999999996
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001060
sculpt: sculpt.py
anchor:
  lon: -105.474337575
  lat: 39.120329999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000729241495C5E5AC06DCDB117658F43401F9A1EB95A5E5AC08B42812D658F43403D0FEECE5A5E5AC0DCECB4DA688F4340C5A7A55E5C5E5AC0BE77E5C4688F4340729241495C5E5AC06DCDB117658F4340
  bbox:
  - -105.4743878
  - 39.1202726
  - -105.4742873
  - 39.1203874
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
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

# 85001060 — Tarryall School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1921 one-room white frame school rectangular one story front south gable open bell tower cupola, metal roof, symmetrical windows, teacherage separate.

## Match decision

assumptive nearest score21 dist19m 103m2; flagged.
Chosen GERS `70fffbaa-7e08-4418-adf8-1fc5ec5cad98` v4, score 21.3, dist 18.7 m,
area 103 m², margin 2.9, sources Microsoft ML Buildings, Overture height None, name None, evidence ['dist 18.7m'].
Anchor = footprint ring vertex-mean (-105.474337575, 39.120329999999996), never the NRHP point [-105.47408145399999, 39.12042577200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.4×8.2 m block (u at -87.9°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.6 m / total 6.2 m — one-story+belfry form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 85001060 Tarryall School (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/3.5 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: open bell tower cupola sunken token in roof; symmetrical windows oversized/irregular vs white frame school photo
footprintProblem: none — assumptive match
