---
nrhp_ref: 100012532
name: First Unitarian Congregational Church
state: new-hampshire
county: hillsborough
city: Wilton
address: 586 Isaac Frye Highway
gers_id: 1f7c019a-c904-4780-958d-91b7666d79b2
overture_version: 2
status: finished
held_reason: null
lon: -71.776612
lat: 42.83154505
eave_height_m: 7.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012532
sculpt: sculpt.py
anchor:
  lon: -71.776612
  lat: 42.83154505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c98dc28b2f151c0e3e6afeb726a454097be219eb6f151c0855a7803716a4540143fc6dcb5f151c0b0ff3a376d6a454099188167b1f151c00f8c721f6f6a45401c98dc28b2f151c0e3e6afeb726a4540
  bbox:
  - -71.7767711
  - 42.831458
  - -71.7764529
  - 42.8316321
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012532 — First Unitarian Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Not digitized at NPS (placeholder PNG); no Mapillary pano. NH DHR release: dedicated 1861, two-story clapboard Greek+Gothic Revival, symmetrical facade pedimented central entrance in gable end, centered two-tier bell tower clapboarded narrow corner boards, octagonal wooden spire weathervane ball finial, composite gothic-arched window with quatrefoil in circular enclosure, 1924 1.5-story rear Sunday-school wing.

## Match decision

confident point-in-footprint: score107.9 dist0 area304.4 (23.2x13.4m), next 71m. Anchor = footprint ring vertex-mean (-71.776612, 42.83154505), never the NRHP point [-71.77650023899997, 42.83155321500004].
Primary GERS `1f7c019a-c904-4780-958d-91b7666d79b2` v2, score 107.9, dist 0.0 m, area 304.4 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 16°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 7.5 m / total 19.0 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 100012532 First Unitarian Congregational Church
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Verify the columned entrance porch against evidence; DHR describes a pedimented central entrance, not necessarily a portico.
footprintProblem: none
Confident footprint; two-storey clapboard nave plus lower rear Sunday-school wing fit the 23.2x13.4m outline.
Centred two-tier bell tower with octagonal spire and finial matches the documented silhouette; spire is not confused with a dome.
Tall Gothic side windows, symmetrical facade windows, central door and quatrefoil/disc above are present and regular.
White clapboard/dark roof palette is correct; corner boards and narrow tower trim are only implied.
No spurious chimneys/dormers in regression pass.
