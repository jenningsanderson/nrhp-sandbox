---
nrhp_ref: '93000989'
name: Justis, Thomas, House
state: delaware
county: new_castle
city: Wilmington
address: 1001 Milltown Rd., Mill Creek Hundred
gers_id: ae38028d-a3a9-4ee8-8010-23f6c1fb1367
overture_version: 2
status: finished
lon: -75.65833714545455
lat: 39.733968681818176
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000989
anchor:
  lon: -75.65833714545455
  lat: 39.733968681818176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ca880b4023ea52c0312b6fa2f1dd4340eea9413d22ea52c068a6c52aefdd434055922bab1fea52c043c472f0f1dd434043aed4b320ea52c006161b4ef4dd4340192c8b7821ea52c03cb94b87f3dd4340b3a899ff21ea52c0bed9e6c6f4dd4340ee8f9cf122ea52c01eceb2ddf3dd4340e240a3cf22ea52c036864a6df3dd4340775c9e1823ea52c05471e316f3dd4340300cfdb822ea52c01fa6d82cf2dd4340ca880b4023ea52c0312b6fa2f1dd4340
  bbox:
  - -75.6584015
  - 39.7338613
  - -75.6581829
  - 39.7340325
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000989 — Justis, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: stuccoed stone vernacular Federal, 1804-16 SW section two-story three-bay double-pile side-passage + c.1900 frame Colonial Revival NE wing extending facade to five bays/centre door, three rooms deep forming 1-story rear kitchen wing with large exterior stone chimney. Both stuccoed unified; 9/9 sash paneled shutters first floor, 6/9 louvered second, original six-panel door deep reveal/transom/Federal surround. West endwall windowless 1st/2nd, three small attic windows; rear one window/floor original section. East endwall irregular, Dutch door, three 9/9 second, gable 1/1, full-length screened porch shed roof on four Tuscan columns. Continuous gable roof, endwall chimneys (west interior brick, east exterior brick forward of ridge). Kitchen wing side doors+2/2 windows, west open porch, east gable hood. Photos pp.1 facade NW view,3 door,5 west end viewed.

Identity confidence: confident — Overture name 'Thomas Justis House', score 36.5, footprint main block + rear wing shape matches Sec.7 plan (facade SE parallel Milltown Rd). Chosen GERS ae38028d-a3a9-4ee8-8010-23f6c1fb1367 v2,
score 36.5, dist 19.3 m, area 198.9 m2,
Overture height 4.438427448272705, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Thomas Justis House",
evidence ['dist 19.3m', "name-sim 0.63 'Thomas Justis House'"]. NRHP point [-75.65816922399995, 39.73418176700005] (never the anchor).
Match decision: Top candidate kept (score 36.5>=34, name match) over nearer unnamed 1ae981ee (35.2, 4.8 m, 83.9 m2, too small/north) and 3c802b3e (29.2). Footprint u-7..9.5/v-9.6..0.1 main + rear wing u-3.2..4.85/v0.1..5.35 (ANG 35 deg, facade SE); east screened porch restored outside footprint per Sec.7.
Anchor = footprint ring vertex-mean (-75.65833714545455, 39.733968681818176), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.8 m, total 10.6 m. Main eave 6.8 m, continuous gable ridge 9.8 m, end chimneys 10.6 m, rear kitchen ridge 5.0 m from Sec.7 two-story form + Photo p.1; Overture height 4.44 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ33 (independent, did not sculpt) — 93000989 Justis, Thomas, House
Final scores: 4.0/3.5/3.5/4.0/4.0 = 3.8
Verdict: PASS
Largest discrepancy: No shutters anywhere, though Sec.7 specifies paneled first-floor and louvered second-floor shutters, and the Federal door surround/transom is absent.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Five-bay two-story block under a continuous gable, 1-story rear kitchen wing, east full-length screened-porch roof on four columns and kitchen west porch match Sec.7/Photo p.1. Facade rhythm, windowless west endwall with attic windows, irregular east endwall with Dutch door/gable window and rear windows are right, though facade windows are uniform width (c.1900 section narrower) and one rear window is extra. End chimneys (east forward of ridge), kitchen stone chimney and cornice present; east door hood and screening missing, brick chimneys roof-coloured. Materials scored from sculpt.py: pale stucco texture unifying both sections and grey roof match. Footprint main-plus-rear-wing shape matches the plan; screened porch restored outside it.
Identity confidence: confident — Overture name 'Thomas Justis House' and footprint plan/facade orientation match Sec.7.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
