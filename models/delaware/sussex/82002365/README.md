---
nrhp_ref: '82002365'
name: Draper House
state: delaware
county: sussex
city: Milford
address: 200 Lakeview Ave.
gers_id: 91da579b-0b0a-4557-8fc3-4238fb0c73a2
overture_version: 4
status: finished
lon: -75.432790875
lat: 38.9101571
eave_height_m: 7.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002365
anchor:
  lon: -75.432790875
  lat: 38.9101571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c1430713b5db52c02497ff907e744340e5643d10b4db52c0e9f417d57d74434021c5a5cfb3db52c05449aeac7e744340eda3ae10b1db52c06d077eaf7c744340f9991f24b0db52c0427c60c77f74434033a9fcc6b2db52c035c86eb081744340fe7e315bb2db52c00a15771783744340d46f157ab3db52c03aad80e783744340c1430713b5db52c02497ff907e744340
  bbox:
  - -75.4329269
  - 38.9100551
  - -75.4326258
  - 38.9102754
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 69f5baa0-1398-4438-a026-3b667d9e7c99
  judge_agent: 3f2dda6c-67e9-472d-b7b3-71880cc23fa8
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002365 — Draper House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

2-story 5-bay center-hall frame on raised brick foundation, hip roof box cornice/modillions, dormers each face (front two + massive center), telescoping corner turret cone roof (casements 3rd floor), smaller truncated turret right rear flat/cut-shingle, projecting center bay Palladian 2nd floor + entrance 1st, full three-sided Ionic porch with glass-enclosed right section, 2 chimneys, 2-story rear wing. Photo p.1 viewed (turret left, porch, glass section right).

Match decision: top candidate chosen, point-in-footprint. Frame u=65deg along NW front facade (Lakeview Ave), v NW; footprint L = front porch/turret strip + main + rear wing SE, splits inferred. Anchor unverified.

Identity confidence: high — point-in-footprint, large corner-lot footprint, form matches photo. Chosen GERS 91da579b-0b0a-4557-8fc3-4238fb0c73a2 v4,
score 90.0, dist 0.0 m, area 304.7 m2,
Overture height 5.908131122589111, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.43284156099998, 38.91019687600004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.432790875, 38.9101571), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 7.4 m, total 13.2 m. Eave 7.4/hip ridge 10.9, turret cone 13.2 from photo; Overture height 5.91 is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

Final scores: 3.5/3.5/4.0/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Porch roof is fragmented and rear/side elevations are comparatively blank, with turret slightly overscaled.
footprintProblem: none

Identity: high (point-in-footprint at 200 Lakeview Ave., large corner-lot form matches photo). Justification: 2-story 5-bay mass, hip roof, telescoping cone turret, smaller rear turret, projecting center bay/Palladian, three-sided porch with glass section, dormers and two chimneys capture the documented silhouette; openings are regular on front. Materials pale clapboard/dark roof plausible though foundation reads grey. Passes narrowly; fix porch continuity and side/rear fenestration next round.

Judge: separate critical judge J6, did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render with cached nomination text/photos.
