---
nrhp_ref: 95000438
name: Carnegie Public Library
state: colorado
county: las-animas
city: Trinidad
address: 202 N. Animas St.
gers_id: 39caf345-aa3a-4c95-82be-5fd287378684
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.50834645
lat: 37.168284050000004
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000438
sculpt: sculpt.py
anchor:
  lon: -104.50834645
  lat: 37.168284050000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000422C51AC89205AC0F4E159828C9542408FF172228B205AC0837467DC8A954240E3F2695F8A205AC0DE4FD724899542404257C7968A205AC0D8EEC3E688954240789B374E8A205AC0790030438895424060CF32E689205AC044352559879542403DF94F9289205AC0C1E03F82879542401FB52EDA88205AC08C2FDAE385954240EBBEAD0587205AC067672CF5879542402CDC4D4B87205AC01F590A9288954240F1811DFF85205AC001DE02098A9542407AEF5EA486205AC02424777D8B954240F064DC7987205AC0DBB3F85E8D9542404ADEEF0687205AC0F9B2FEE08D9542404F255EF987205AC075E2170390954240663046248A205AC0BE9A4D918D954240422C51AC89205AC0F4E159828C954240
  bbox:
  - -104.5084921
  - 37.1681485
  - -104.5081785
  - 37.1684574
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000438 — Carnegie Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Carnegie library one story raised garden level ashlar quarry/smooth sandstone, metal standing seam hipped+gable roof parapet, full-height pedimented portal classical columns dentiled cornice water table, round-arched windows stained transoms keystones.

## Match decision

score115 point-in+name+address margin95; 502m2.
Chosen GERS `39caf345-aa3a-4c95-82be-5fd287378684` v2, score 115.0, dist 0.0 m,
area 502 m², margin 94.5, sources OpenStreetMap, Microsoft ML Buildings, Overture height 8.445761680603027, name 'Carnegie Public Library', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Carnegie Public Library'"].
Anchor = footprint ring vertex-mean (-104.50834645, 37.168284050000004), never the NRHP point [-104.50832504399995, 37.16820622700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.4×25.2 m block (u at 35.1°, front +v), hip roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.4 m / total 9.2 m — Overture 8.45m ~roof; form eave/total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 95000438 Carnegie Public Library (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/2/4/4.5 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: full-height pedimented portal with columns displaced/token at rear; round-arched windows sparse, raised garden level weak
footprintProblem: none
