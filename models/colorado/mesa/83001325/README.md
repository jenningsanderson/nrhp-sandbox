---
nrhp_ref: 83001325
name: Kettle-Jens House
state: colorado
county: mesa
city: Clifton
address: 498 32nd Rd.
gers_id: 5a3f7f8d-76b3-48ae-af12-9a6313d92022
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.459052575
lat: 39.076953591666665
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001325
sculpt: sculpt.py
anchor:
  lon: -108.459052575
  lat: 39.076953591666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000D000000F22D07D5611D5BC032B55B81D78943407BBB2539601D5BC0277D6B71D789434028BDCA35601D5BC0B51DAE30D889434070833529601D5BC0205ED72FD8894340582A5E1B601D5BC0D7B90E7ADB8943404649A35D601D5BC096F8927CDB894340C9CB9A58601D5BC0711C78B5DC89434051C07630621D5BC0D152C3C8DC8943409EB9E23D621D5BC0CC2B3295D989434080FFF7F1611D5BC0792DD791D9894340923CD7F7611D5BC01A59E839D88943409E2FACD1611D5BC085991139D8894340F22D07D5611D5BC032B55B81D7894340
  bbox:
  - -108.4591212
  - 39.0768873
  - -108.4589909
  - 39.0770503
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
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

# 83001325 — Kettle-Jens House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1.5-story Queen Anne frame two porches several gables tower conical spire, large front gambrel/gable arch window diamond, wraparound porch posts, shingle siding.

## Match decision

assumptive nearest score33 dist7m 179m2; flagged <34.
Chosen GERS `5a3f7f8d-76b3-48ae-af12-9a6313d92022` v2, score 33.0, dist 7.0 m,
area 179 m², margin 33.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.561281442642212, name None, evidence ['dist 7.0m'].
Anchor = footprint ring vertex-mean (-108.459052575, 39.076953591666665), never the NRHP point [-108.45920047199996, 39.076999466000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×11.1 m block (u at 88.5°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 7.6 m — Overture 3.56m ~eave; gable/tower form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 83001325 Kettle-Jens House (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/3/3.5/3.5 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: conical-spire tower present but large gambrel front gable with arch/diamond window and wraparound porch weak; windows sparse
footprintProblem: none — assumptive match
