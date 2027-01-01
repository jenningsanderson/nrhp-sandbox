---
nrhp_ref: 94001012
name: Handy Chapel
state: colorado
county: mesa
city: Grand Junction
address: 202 White Ave.
gers_id: 1447a4d0-9ebd-4f04-9c69-1ce37ee69179
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.56927203999999
lat: 39.069458850000004
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001012
sculpt: sculpt.py
anchor:
  lon: -108.56927203999999
  lat: 39.069458850000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B000000393F6AB86D245BC00F441669E2884340AA9B8BBF6D245BC04F13C7CBE4884340C7F6B5896E245BC03ED6E7C5E48843403337DF886E245BC03270E591E48843409D5D633C6F245BC0B5F2DC8CE48843401ADB6B416F245BC0AEE7B523E68843403733FAD170245BC08A6DF717E688434014B93BC670245BC069194E3EE2884340DF217B736E245BC09ED0EB4FE2884340AA81E6736E245BC0FD063763E2884340393F6AB86D245BC00F441669E2884340
  bbox:
  - -108.569386
  - 39.0694044
  - -108.5691968
  - 39.0695233
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001012 — Handy Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 historic viewed: Handy Chapel brick stone foundation white stucco, main gable asphalt narrow eaves, two-story bell tower SW open upper shake lower no bell, south entrance stoop, arched windows additions.

## Match decision

score64 dist1m name margin44; 170m2.
Chosen GERS `1447a4d0-9ebd-4f04-9c69-1ce37ee69179` v2, score 64.1, dist 0.9 m,
area 170 m², margin 44.4, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.9144091606140137, name 'Handy Chapel', evidence ['dist 0.9m', "name-sim 1.00 'Handy Chapel'"].
Anchor = footprint ring vertex-mean (-108.56927203999999, 39.069458850000004), never the NRHP point [-108.56938151399999, 39.069529834000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×16.1 m block (u at -88.9°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.2 m / total 7.4 m — Overture 3.91m ~eave; gable/tower form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 94001012 Handy Chapel (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: two-story open bell tower token at corner; arched windows irregular and south entrance stoop weak
footprintProblem: none
