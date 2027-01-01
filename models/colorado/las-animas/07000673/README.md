---
nrhp_ref: 1835451
name: Aultman House
state: colorado
county: las-animas
city: Trinidad
address: 711 Colorado Ave.
gers_id: 1f1cfcb6-2444-45fd-8706-6fa0d23a0209
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.51691104
lat: 37.175475490000004
eave_height_m: 4.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000673.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000673.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000673
sculpt: sculpt.py
anchor:
  lon: -104.51691104
  lat: 37.175475490000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B00000049DE944D14215AC016A64AEF7696424049DE944D14215AC0F8109E1A79964240009C285316215AC0F8109E1A79964240363CBD5216215AC00CEA5BE674964240B98D06F016215AC00CEA5BE674964240B98D06F016215AC09549682673964240CC49833614215AC02A093F277396424096A9EE3614215AC041B566D0759642406D5BEF9213215AC041B566D0759642406D5BEF9213215AC016A64AEF7696424049DE944D14215AC016A64AEF76964240
  bbox:
  - -104.517025
  - 37.1753891
  - -104.5168197
  - 37.1755708
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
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

# 07000673 — Aultman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1.5-story Queen Anne red brick buff sandstone foundation, steep hipped asphalt roof cross gables hipped dormer finials, massive two-story round brick tower conical roof west, square tower pyramidal, wraparound porch sandstone wall, segmental arches.

## Match decision

score35 dist5m margin12; 260m2.
Chosen GERS `1f1cfcb6-2444-45fd-8706-6fa0d23a0209` v4, score 34.8, dist 5.2 m,
area 260 m², margin 11.6, sources Microsoft ML Buildings, Overture height 5.545222759246826, name None, evidence ['dist 5.2m'].
Anchor = footprint ring vertex-mean (-104.51691104, 37.175475490000004), never the NRHP point [-104.51683984299996, 37.17534438800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.2×20.1 m block (u at 0.0°, front +v), hip roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.2 m / total 8.0 m — Overture 5.55m mid-roof; form eave/total towers above.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 07000673 Aultman House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/2.5/3.5/4 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: massive round tower and square pyramidal tower sunken tokens in hip roof; wraparound porch, cross gables and finials absent, windows sparse
footprintProblem: none
