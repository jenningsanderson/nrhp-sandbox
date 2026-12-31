---
nrhp_ref: 82001877
name: Canaan Chapel
state: new-hampshire
county: strafford
city: Barrington
address: Canaan Rd.
gers_id: eb3d0f2e-ba3b-4b34-93bd-09907dce22e5
overture_version: 2
status: finished
held_reason: null
lon: -71.10075925000001
lat: 43.2025205
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001877
sculpt: sculpt.py
anchor:
  lon: -71.10075925000001
  lat: 43.2025205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae49b72572c651c07a17efc7ed994540cb14731074c651c03f19e3c3ec994540dd99098673c651c0882d3d9aea994540a88c7f9f71c651c0c32b499eeb994540ae49b72572c651c07a17efc7ed994540
  bbox:
  - -71.100834
  - 43.202472
  - -71.100685
  - 43.202569
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001877 — Canaan Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

1881 one-story wood frame 24x40ft, pitched roof, chimney, white clapboards, split-stone foundation no cellar; road facade entrance door + window right at street level + window center of gable above; three 6/6 windows each east/west side with green shutters; rear blank; 18x76ft 8-bay horseshed behind (not modelled, separate).

## Match decision

Top candidate eb3d0f2e score24.6 dist15.4m area77m2 10x7.8m vs nomination 12.2x7.3m accepted assumptive (<=25m, rural Canaan Rd, size convergence). Others >105m rejected.
Anchor = footprint ring vertex-mean (-71.10075925000001, 43.2025205), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 6.0 m from nomination dimensions/form and
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82001877 Canaan Chapel
Judge agent: separate judge
Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Foundation band uses green shutter accent; recolour split-stone foundation and confirm assumptive rural match.
footprintProblem: unsure-match
One-storey white clapboard 24x40-ft chapel, road door/window and gable window match Section 7.
Three shuttered 6/6 windows per side and blank rear are correct and regular.
Chimney and eaves band complete simple silhouette; horseshed omission is flagged.
Size convergence at 15.4 m is plausible, not proven; materials colour error is the main fix.
