---
nrhp_ref: 83003880
name: Como Roundhouse, Railroad Depot and Hotel Complex
state: colorado
county: park
city: Como
address: Off U.S. 285
gers_id: 2af40ea8-7847-4615-9bf7-96824125d1af
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.8921694
lat: 39.31682995
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003880.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003880.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003880
sculpt: sculpt.py
anchor:
  lon: -105.8921694
  lat: 39.31682995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ABA22E081B795AC0E03CE64D8FA84340812381061B795AC053EA92718CA843404D1C2F9317795AC0D0679B768CA84340779BDC9417795AC05DBAEE528FA84340ABA22E081B795AC0E03CE64D8FA84340
  bbox:
  - -105.8922749
  - 39.316786
  - -105.8920639
  - 39.3168739
publishable: false
footprint_problem: partial-complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003880 — Como Roundhouse, Railroad Depot and Hotel Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 hotel viewed: complex = rusticated stone roundhouse six arch stalls 125x62ft, Georgian Revival hotel two 2-story brick sections central 1-story wing hipped roofs six chimneys, one-story frame depot. Modelled matched footprint section only.

## Match decision

score56 dist14m 176m2/18.1x9.7m (hotel/depot section); named roundhouse 775m2 at 97m is separate complex building, not this footprint — flagged complex partial.
Chosen GERS `2af40ea8-7847-4615-9bf7-96824125d1af` v2, score 55.6, dist 13.9 m,
area 176 m², margin 25.6, sources OpenStreetMap, Microsoft ML Buildings, Overture height 2.58392333984375, name None, evidence ['dist 13.9m', 'polygon-overlap 0.98'].
Anchor = footprint ring vertex-mean (-105.8921694, 39.31682995), never the NRHP point [-105.89192178827098, 39.31693288959628].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.1×9.7 m block (u at 0.2°, front +v), hip roof, 2 stories.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 9.8 m — Overture 2.58m is wing height rejected; 2-story section form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 83003880 Como Roundhouse, Railroad Depot and Hotel Complex (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2/3.5/2 = 2.60
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: roundhouse arch stalls, second hotel section/central wing and depot absent; single hip block with token annex does not read as complex
footprintProblem: partial-complex — one hotel section only
