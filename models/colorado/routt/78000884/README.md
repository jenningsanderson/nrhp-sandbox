---
nrhp_ref: 78000884
name: Steamboat Springs Depot
state: colorado
county: routt
city: Steamboat Springs
address: 39265 Routt County Rd. 33B
gers_id: 298f6f48-e4dc-4bc6-bec0-49cb36756182
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.842733125
lat: 40.489296275
eave_height_m: 6.9
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000884.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000884.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000884
sculpt: sculpt.py
anchor:
  lon: -106.842733125
  lat: 40.489296275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000058A60469EBB55AC0A2E7BB00A03E4440D88349F1F1B55AC0E13433E9A53E4440843A9B44F3B55AC08FE62384A23E4440CEBCC1BCECB55AC0E558839C9C3E444058A60469EBB55AC0A2E7BB00A03E4440
  bbox:
  - -106.8429729
  - 40.4891544
  - -106.8424933
  - 40.4894382
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000884 — Steamboat Springs Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 south facade viewed: two-story red brick depot plus long one-story wing (slightly T), north/south six bays east two west one, rock/mortar foundation, stretcher bond soldier heads rusticated quoins, medium hip roof two-story part bellcast hip wing, boxed cornice scrolled brackets, two capped chimneys, off-center south main door, stone sills, wing bay windows.

## Match decision

score90 point-in-footprint margin90; 526m2/39.3x13.3m overall depot+wing rectangle.
Chosen GERS `298f6f48-e4dc-4bc6-bec0-49cb36756182` v2, score 90.0, dist 0.0 m,
area 526 m², margin 90.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.90448522567749, name 'Depot Art Center', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.842733125, 40.489296275), never the NRHP point [-106.84268635699999, 40.489223587000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.3×13.3 m block (u at -30.6°, front +v), hip roof, 2 stories.
2. Openings/features: 6 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.9 m / total 9.6 m — Overture 4.90m below two-story eave/photo; eave 6.9 total 9.6 form-based.
Gaps/inference: wing not separately massed within rectangle; brackets/bay windows simplified. Mapillary not used.

## Judge reviews

# Independent judge — 78000884 Steamboat Springs Depot (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: two-story depot plus long one-story bellcast-hip wing modelled as one full-height hip block; scrolled brackets, bay windows and off-center door absent, windows tiny
footprintProblem: none — overall rectangle, wing not separately massed
