---
nrhp_ref: 100004859
name: Langdon Meeting House
state: new-hampshire
county: sullivan
city: Langdon
address: Five Walker Hill Rd.
gers_id: 504804f9-d289-48db-b4a1-8cdab023fa65
overture_version: 2
status: finished
lon: -72.37951785
lat: 43.16695965
eave_height_m: 6.4
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004859.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004859.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004859
sculpt: sculpt.py
anchor:
  lon: -72.37951785
  lat: 43.16695965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d96619984b1852c0b6e743616195454021e5cc1b4c1852c095939a875d954540ed985f72481852c0b398d87c5c954540a61aacee471852c0d5ec815660954540d96619984b1852c0b6e7436161954540
  bbox:
  - -72.3796453
  - 43.166885
  - -72.3793904
  - 43.1670343
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004859 — Langdon Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
NPS Text+Photos not digitized (placeholder PNG). Substitute nomination copy (historicdoc.com/reports/NR-LangdonMeetingHse.pdf via search) + Wikipedia: 1801-03 simplified Georgian/Greek Revival 1851, two-story wood frame 40x50ft, white pine clapboards, slate gable roof E-W, granite foundation, three-story 1851 steeple at west roof end (tower window, belfry paired louvered shutters all sides), west 5-bay gable facade center entry hip-roof porch square columns, south 7-bay facade center double-door pediment entry, 6/6 first floor 12/12 second.

## Match decision
identity_held exact-name: candidate named 'Langdon Meeting House' class church 242.5m2 but 201.4m from NRHP point (point off; name+size 18.6x13.3 vs 15.2x12.2m converge); municipal office 1279m2 rejected. Chosen GERS `504804f9-d289-48db-b4a1-8cdab023fa65` v2, score 25.0, dist 201.4 m, area 242.5 m2, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.37951785, 43.16695965), never the NRHP point (-72.37985535899998, 43.16509041200004).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at -10.8 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 6.4 m / total 15.6 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100004859 Langdon Meeting House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Give the west porch its documented hip roof and pair the belfry louvered shutters; model sits inside an oversize named outline.
footprintProblem: too-big

White 40x50 ft two-story block, slate gable, west 5-bay facade and south 7-bay facade with center double door match the substitute nomination evidence.
Three-story west steeple with tower window and belfry stage is present; pyramid cap is a simplification of the steeple termination.
Window rhythm is regular and two full floors; 6/6 vs 12/12 sash distinction is not legible at model scale.
Exact-name footprint convergence is strong despite the 201 m NRHP point offset; outline is larger than the 15.2x12.2 m body modelled.
