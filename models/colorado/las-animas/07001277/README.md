---
nrhp_ref: 1835711
name: East Street School
state: colorado
county: las-animas
city: Trinidad
address: 206 East St.
gers_id: e4971209-464e-4533-8821-d948e6dfb97e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.49592682352942
lat: 37.17086746470588
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001277
sculpt: sculpt.py
anchor:
  lon: -104.49592682352942
  lat: 37.17086746470588
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000027D30DB9BE1F5AC03621AD31E89542401C841497BE1F5AC01E2796A5E79542406D42B51CC31F5AC032CC09DAE49542406D2E4844C21F5AC08147AF61E1954240F0CAE48AC11F5AC027CE9BD4E1954240AAB129FCBE1F5AC0CD4B0F54D7954240ABCBCE47BE1F5AC0043D2F70D49542403C11C479B81F5AC038729307D89542404860BD9BB81F5AC0506CAA93D89542406737E96CB71F5AC08B0E924FD99542401924D813B81F5AC08978EBFCDB954240E1E4C814BD1F5AC0204432E4D8954240636424D6BD1F5AC048B76FFFDB95424099A8948DBD1F5AC01861E52BDC9542401B98816FBF1F5AC097C5C4E6E39542401D627259BB1F5AC06C825E6EE6954240175AE729BC1F5AC00597D8C6E995424027D30DB9BE1F5AC03621AD31E8954240
  bbox:
  - -104.4962837
  - 37.1705456
  - -104.4955704
  - 37.1711968
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001277 — East Street School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: elongated one-story red brick U-plan school full basement exposed north, concrete foundation variegated brick modified common bond, parapets hide low shed roofs, boarded windows, chimney, courtyard rear.

## Match decision

assumptive nearest score31 dist9m 1421m2 U-plan; no alternative <189m flagged.
Chosen GERS `e4971209-464e-4533-8821-d948e6dfb97e` v4, score 30.6, dist 9.4 m,
area 1421 m², margin 17.1, sources Microsoft ML Buildings, Overture height 4.957536220550537, name None, evidence ['dist 9.4m'].
Anchor = footprint ring vertex-mean (-104.49592682352942, 37.17086746470588), never the NRHP point [-104.49589437899999, 37.17091222100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 63.1×44.8 m block (u at -68.7°, front +v), flat roof, 1 story.
2. Openings/features: 12 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.6 m / total 5.1 m — Overture 4.96m ~parapet.
Gaps/inference: U courtyard simplified rectangle. Mapillary not used.

## Judge reviews

# Independent judge — 07001277 East Street School (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3.5 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: U-plan courtyard filled into solid flat slab; exposed basement, parapet/shed roofs and boarded window rhythm tiny vs photo
footprintProblem: none — assumptive match, U courtyard filled
