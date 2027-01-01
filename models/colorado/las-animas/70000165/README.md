---
nrhp_ref: 70000165
name: Baca House and Outbuilding
state: colorado
county: las-animas
city: Trinidad
address: 300 block of Main St.
gers_id: b56f095d-3603-49ee-9c48-73b3aa2ad777
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.50285835
lat: 37.16910195
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000165
sculpt: sculpt.py
anchor:
  lon: -104.50285835
  lat: 37.16910195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005F96766A2E205AC010711871A6954240F90FE9B72F205AC046E63686A5954240414C1D3F2F205AC0887FD8D2A3954240A7D2AAF12D205AC0520ABABDA49542405F96766A2E205AC010711871A6954240
  bbox:
  - -104.5029125
  - 37.169062
  - -104.5028042
  - 37.1691419
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000165 — Baca House and Outbuilding

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1869 ten-room two-story adobe Baca house, hip roof cupola/chimney, porch entry, small sash windows; 160ft adobe outbuilding/museum behind NOT modelled.

## Match decision

score39 dist1m but footprint 49m2/7.7x6.3m partial house only; 308m2 named museum candidate is outbuilding rejected. Flagged partial.
Chosen GERS `b56f095d-3603-49ee-9c48-73b3aa2ad777` v1, score 38.7, dist 1.3 m,
area 49 m², margin 12.4, sources OpenStreetMap, Overture height None, name None, evidence ['dist 1.3m'].
Anchor = footprint ring vertex-mean (-104.50285835, 37.16910195), never the NRHP point [-104.50291268899997, 37.169085016000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.7×6.3 m block (u at 23.7°, front +v), hip roof, 2 stories.
2. Openings/features: 2 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.2 m / total 8.2 m — two-story adobe/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 70000165 Baca House and Outbuilding (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/2 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: two-story adobe hip form present but plan partial/small, cupola is plain box and porch entry token; small sash rhythm sparse
footprintProblem: partial — footprint covers only part of ten-room house
