---
nrhp_ref: '95001452'
name: Nuestra Senora de Luz Church and Cemetery
state: new-mexico
county: santa_fe
city: Canoncito
address: 13 mi. SE of Santa Fe, N of I-25 frontage rd.
gers_id: a79b8ec2-3854-4bc4-8fa1-58807fe2afef
overture_version: 1
status: finished
held_reason: null
lon: -105.82611766
lat: 35.54930469
eave_height_m: 4.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001452
sculpt: sculpt.py
anchor:
  lon: -105.82611766
  lat: 35.54930469
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000839bd6b7dd745ac0af8273a14dc64140dc847b65de745ac0d64b9d9152c64140164f3dd2e0745ac071fcf5af51c64140b7eadf9ae0745ac0f584251e50c64140a038807edf745ac00c512a8650c6414011f46107df745ac0cd3ffa264dc64140839bd6b7dd745ac0af8273a14dc64140
  bbox:
  - -105.826222
  - 35.5492295
  - -105.8260326
  - 35.5493948
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001452 — Nuestra Senora de Luz Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1880s Nuestra Senora de Luz Church, Canoncito, modest rectangular Territorial adobe church, cement stucco over adobe, stone foundation, pitched metal roof over traditional flat dirt roof, pedimented lintels, paneled doors, wood-lined openings, small bell tower/cupola with cross at front, side addition/sacristy, cemetery around. Photos: white gabled nave, front door with cross, small tower, side windows, lower side wing.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `a79b8ec2-3854-4bc4-8fa1-58807fe2afef` v1, score 35.7, dist 16.9 m,
area 164.3 m², sources OpenStreetMap, Overture name 'Our Lady of Light Church Historic Site;Nuestra Señora de la Luz Church'.
named OSM candidate score 35.7 dist 16.9m 164m2 chosen over nearer unnamed ML rectangle (145m2, 6.4m) because named outline includes nave+side addition matching photos; ML rectangle is nave only. Identity provisional between the two overlapping footprints.
Anchor = footprint ring vertex-mean (-105.82611766, 35.54930469), never the NRHP point
(-105.82603222299997, 35.549558208000064).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -77.3°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 4.4 m / total 6.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Sacristy gable intersecting nave replaced by lower shed roof; white cement stucco; stone foundation bands; pedimented lintels over arched side windows; arched paneled front door and bell opening; eave band.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Sacristy shed roof rebuilt as clean panelized plane, foundation bands grey stone (not near-black accent), white stucco baseColorFactor, regular arched openings. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 95001452 Nuestra Senora de Luz Church and Cemetery (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`95001452-render.png`, 4 azimuths; combined sheet `95001452-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 3.5/3/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: side addition/sacristy roof geometry intersects the nave and white cement stucco is rendered tan
footprintProblem: overlapping-candidates

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Gabled nave, front bell tower/cupola with cross, arched side windows and lower side wing are recognizable; pedimented lintels, paneled door detail and stone foundation are weak.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: overlapping-candidates) -->
footprintProblem: merged

## Re-judge (stage 5)
White cement stucco, lower sacristy shed roof, stone foundation, pedimented lintels and arched door/bell opening fix initial discrepancies; gabled nave and cupola/cross read well, but sacristy roof geometry is striped/messy and foundation band renders near-black.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: sacristy shed roof geometry messy and foundation band too dark
footprintProblem: merged

## Re-judge (stage 6)
White stucco gabled nave, cupola/cross, clean panelized sacristy shed roof, grey stone foundation and regular arched openings/door/bell opening read in all azimuths; some window X-shards remain. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: minor window X-sharding; sacristy still large
footprintProblem: merged
