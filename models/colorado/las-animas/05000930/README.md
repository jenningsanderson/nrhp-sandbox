---
nrhp_ref: 05000930
name: Nichols House
state: colorado
county: las-animas
city: Trinidad
address: 212 E. 2nd St.
gers_id: ec2ad32b-5035-4018-ac28-f4e0cc0a55e3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.5024578125
lat: 37.16735655
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000930
sculpt: sculpt.py
anchor:
  lon: -104.5024578125
  lat: 37.16735655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000571A42DF27205AC0B4965D8B71954240088893452B205AC0BB174E886F954240B530B0332A205AC0A0E238F06A954240DF87838428205AC05E633CEF6B954240AA46AF0628205AC0CAF154D1699542404B13002D27205AC0BE71AD516A954240D46CD4F926205AC0D69F0E75699542408D7BF31B26205AC01D1EC2F869954240571A42DF27205AC0B4965D8B71954240
  bbox:
  - -104.5026411
  - 37.1672808
  - -104.502326
  - 37.1675276
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000930 — Nichols House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: stone house full-width one-story north porch wraps west, projecting gabled bay flared eaves brackets shingled gable triple window, two shingle dormers, leaded casements balconette, steep roof chimneys.

## Match decision

score90 point-in margin66; 417m2 oversize incl porch flagged.
Chosen GERS `ec2ad32b-5035-4018-ac28-f4e0cc0a55e3` v4, score 90.0, dist 0.0 m,
area 417 m², margin 66.5, sources Microsoft ML Buildings, Overture height 6.309482574462891, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-104.5024578125, 37.16735655), never the NRHP point [-104.50243962799999, 37.16737035600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.4×19.6 m block (u at -69.5°, front +v), gable_u roof, 2 stories.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 10.6 m — Overture 6.31m ~eave; total ridge form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 05000930 Nichols House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: wraparound porch displaced to side strip, projecting gabled bay with triple window absent, dormers token; plan oversize vs house in photo
footprintProblem: oversize
