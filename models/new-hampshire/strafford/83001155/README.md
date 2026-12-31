---
nrhp_ref: 83001155
name: Strafford Union Academy
state: new-hampshire
county: strafford
city: Strafford
address: NH 202A and 126
gers_id: 62c7516c-a861-4aad-b6bb-404e97750994
overture_version: 1
status: finished
held_reason: null
lon: -71.122489
lat: 43.268609525
eave_height_m: 6.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001155
sculpt: sculpt.py
anchor:
  lon: -71.122489
  lat: 43.268609525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2e50c20d7c751c04925e1e764a245400e356502d9c751c0513640c461a2454092a92798d6c751c0647f8fb05ea24540465acfb5d4c751c0c8ae59d361a24540c2e50c20d7c751c04925e1e764a24540
  bbox:
  - -71.1226202
  - 43.2685147
  - -71.1223578
  - 43.2687044
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 83001155 — Strafford Union Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

1833 rectangular wood frame on split granite, 36ft wide x44ft deep, two stories, low-pitched gable roof, clapboard; SW gable facade 3 bays, central Greek Revival doorway corner blocks+tablet, 6-panel door, 12/8 sash above 6/6 below; closed pediment semicircular louvered fan; belfry at front of ridge: square stage, octagonal belfry paired antae, louvered pointed-arch openings, entablature, low octagonal drum, hemispherical dome, tall banneret weathervane; sides 4 windows/floor; rear 3 windows, center door, brick chimney.

## Match decision

Top candidate 62c7516c score47.4 dist8.9m area222m2 named Strafford Historic Society (Austin Hall now society) 14.1x15.8m vs nomination 11x13.4m: confident. Others >110m rejected.
Anchor = footprint ring vertex-mean (-71.122489, 43.268609525), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 11.6 m from nomination dimensions/form and
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 83001155 Strafford Union Academy
Judge agent: separate judge
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Model uses nomination 11x13.4 m inside larger 14.1x15.8 m footprint and dome is conical; reconcile footprint and make hemispherical dome.
footprintProblem: too-small
Two-storey clapboard academy, 3-bay SW facade, centre door, pediment fan disc and front belfry match evidence.
Four windows per side per floor and rear door/chimney are regular.
Belfry antae/entablature/banneret weathervane silhouette is well captured.
Named Historic Society footprint supports identity, but rooted size is understated.
