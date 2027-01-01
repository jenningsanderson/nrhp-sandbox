---
nrhp_ref: 84000790
name: Melvin School
state: colorado
county: arapahoe
city: Aurora
address: 4950 S. Laredo St.
gers_id: 2a5e8634-7984-44a3-b7f3-ae319eca8cce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.803517075
lat: 39.626696725
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000790
sculpt: sculpt.py
anchor:
  lon: -104.803517075
  lat: 39.626696725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000E6B974826C335AC0CA4FAA7D3AD043401566EB2A6E335AC0D6879A8D3AD0434092FAFC416E335AC0322DFBBF34D0434099EE1A996C335AC0BBB4E1B034D0434093D222916C335AC08BB443B236D0434075BC13FD6B335AC0797764AC36D043400460F2F56B335AC0BF93BB7438D04340ECD56C8A6C335AC03C11C47938D04340E6B974826C335AC0CA4FAA7D3AD04340
  bbox:
  - -104.8036046
  - 39.626608
  - -104.8034644
  - 39.6267869
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000790 — Melvin School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1922 one-story rectangular 60x25ft school central projecting vestibule 10x17ft, nine bays main facade double-door entry, rear six bays, cedar shingle high gable projecting rafters, narrow white clapboard, square belfry with bell above entry, 1/1 windows dark green trim.

## Match decision

name-convergence: exact name Melvin School score25 dist55m (moved/recreated setting, point off), 189m2/19.6x11.7m vs documented 155m2+vestibule; huge Laredo/Smoky Hill school footprints explicitly rejected. Flagged.
Chosen GERS `2a5e8634-7984-44a3-b7f3-ae319eca8cce` v2, score 25.0, dist 55.2 m,
area 189 m², margin 4.1, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.6554014682769775, name 'Melvin School', evidence ["name-sim 1.00 'Melvin School'"].
Anchor = footprint ring vertex-mean (-104.803517075, 39.626696725), never the NRHP point [-104.80315348699997, 39.62619061100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.6×11.7 m block (u at 88.6°, front +v), gable_u roof, 1 story.
2. Openings/features: 9 front/back bays, 1 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.6 m / total 6.2 m — Overture 3.66m ~eave; total ridge 6.2 belfry above.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 84000790 Melvin School (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/3.5 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: square belfry present but detached-looking and central vestibule token; nine-bay rhythm irregular with oversized green windows on side
footprintProblem: none — name-only match 55m from point
