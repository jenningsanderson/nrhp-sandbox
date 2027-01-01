---
nrhp_ref: 5
name: First Baptist Church
state: colorado
county: las-animas
city: Trinidad
address: 809 San Pedro St.
gers_id: c3a28077-2fbe-4afa-856b-ea6817e61d6a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.508201125
lat: 37.1754971875
eave_height_m: 6.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000005.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000005.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000005
sculpt: sculpt.py
anchor:
  lon: -104.508201125
  lat: 37.1754971875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003845ECB886205AC02D10F39B789642408BE1EA0088205AC016CE24A078964240085FF30588205AC0F4797BC674964240BB2308FC86205AC0A17B20C374964240F1C39CFB86205AC03BCA1C26759642401000C1C183205AC0AC0F351B7596424028428FBD83205AC0E6BF513C7896424003A557B986205AC04BFB8B45789642403845ECB886205AC02D10F39B78964240
  bbox:
  - -104.5083022
  - 37.1754383
  - -104.5080408
  - 37.1755562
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

# 00000005 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1890 Romanesque buff rock-faced sandstone blue trim, T plan steep cross-gable asbestos shingle, round corner tower conical roof arched entry, rose window gable, row small arched windows, stucco rear, transepts.

## Match decision

assumptive nearest score30 dist23m named United Presbyterian Church (later occupant) 260m2; no alternative <300m flagged.
Chosen GERS `c3a28077-2fbe-4afa-856b-ea6817e61d6a` v2, score 29.8, dist 23.3 m,
area 260 m², margin 29.8, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.665188789367676, name 'United Presbyterian Church', evidence ['dist 23.3m', "name-sim 0.52 'United Presbyterian Church'"].
Anchor = footprint ring vertex-mean (-104.508201125, 37.1754971875), never the NRHP point [-104.50816667199996, 37.17523653400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.1×13.0 m block (u at -0.5°, front +v), gable_v roof, 2 stories.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.18 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.2 m / total 10.5 m — Overture 5.67m below eave; tower/gable form total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 00000005 First Baptist Church (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3.5 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: round corner tower with conical roof and arched entry shrunk to rear token (small pinnacle is not the tower); rose window and T-plan transepts absent, arched windows tiny
footprintProblem: none — assumptive match
