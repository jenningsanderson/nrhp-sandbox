---
nrhp_ref: 95001338
name: Loma Community Hall
state: colorado
county: mesa
city: Loma
address: 1341 Co. Rd. 13
gers_id: b59a3cc3-110d-48ce-ba0f-b55703296967
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.8136524375
lat: 39.19901975
eave_height_m: 5.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001338
sculpt: sculpt.py
anchor:
  lon: -108.8136524375
  lat: 39.19901975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000387C77D011345BC0E40F069E7B994340DD66857D16345BC0D3D226987B994340E9876C7B16345BC0C936154E779943407A3DF3CD11345BC0DB73F453779943400FFDC9CE11345BC08D463EAF78994340AA4E626B11345BC0220615B0789943403F0E396C11345BC0EB76514F7A994340A4BCA0CF11345BC056B77A4E7A994340387C77D011345BC0E40F069E7B994340
  bbox:
  - -108.8138727
  - 39.1989534
  - -108.8135632
  - 39.199085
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

# 95001338 — Loma Community Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Loma hall one-story wood rectangular 82x48ft front vestibule barrel/rolled asphalt roof, brick chimneys north/south, pairs 6/6 windows high, basketball court stage ticket booths.

## Match decision

assumptive nearest score23 dist17m 370m2 vs documented 366m2 excellent size; flagged.
Chosen GERS `b59a3cc3-110d-48ce-ba0f-b55703296967` v2, score 22.7, dist 17.3 m,
area 370 m², margin 6.5, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.430843353271484, name None, evidence ['dist 17.3m'].
Anchor = footprint ring vertex-mean (-108.8136524375, 39.19901975), never the NRHP point [-108.81376492299995, 39.19879815100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.7×14.5 m block (u at 0.2°, front +v), gable_u roof, 1 story.
2. Openings/features: 6 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 5.2 m / total 7.8 m — Overture 4.43m below eave; barrel approximated gable.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 95001338 Loma Community Hall (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/3.5 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: barrel roof approximated as gable and front vestibule absent; paired high windows sparse, chimneys present
footprintProblem: none — assumptive size match
