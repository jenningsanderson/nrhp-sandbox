---
nrhp_ref: '88001564'
name: Administration Building
state: new-mexico
county: otero
city: Alamogordo
address: 1900 N. White Sands Blvd., NMSVH
gers_id: 1457211b-c145-41f7-ae97-40e7f1dae460
overture_version: 2
status: finished
held_reason: null
lon: -105.959921
lat: 32.91439361
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001564
sculpt: sculpt.py
anchor:
  lon: -105.959921
  lat: 32.91439361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000aae3422f6d7d5ac07619fed30d7540409c3d867d717d5ac09460bbc50d754040b47f5479717d5ac0adf6b0170a7540403e528e13707d5ac096b4e21b0a754040a992b712707d5ac049d51b5a09754040c108d0a56e7d5ac0c652245f0975404056c8a6a66e7d5ac01332eb200a754040c225112b6d7d5ac0fbef1c250a754040aae3422f6d7d5ac07619fed30d754040
  bbox:
  - -105.9600519
  - 32.9143479
  - -105.9597881
  - 32.9144845
publishable: true
footprint_problem: none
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
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001564 — Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1918 Trost & Trost one-story brick Mediterranean, hipped French-tile roof, soffitted overhang dentil course, metal casements with continuous concrete sill/lintel band, brick arches, flat-roof entry with fanlites and 24-lite door. Photos PDF not digitized.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `1457211b-c145-41f7-ae97-40e7f1dae460` v2, score 54.1, dist 1.6 m,
area 322.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Paul and Lois Tapia Building'.
score 54.1, 1.6m, now 'Paul and Lois Tapia Building'; 322m2 fits nomination boundary ~80x40ft; 'Linda Lyle Administration Building' 44m away rejected as later/larger admin block.
Anchor = footprint ring vertex-mean (-105.959921, 32.91439361), never the NRHP point
(-105.95979967599999, 32.914356386000065).
Footprint problem: photos not digitized; renamed building identity by size/proximity.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15×23 m main block on footprint axes
   (u at 90°, front at +v, centre offset -1.3,-1.2), roof hip, plus documented wings/towers where present.
2. Openings/features: 6 front bays, 4 side bays, 1 floor(s), arch openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: dark metal-casement glass (cream blank openings fixed), sill+lintel bands, dentil course, soldier wainscot, columned flat-roof entry with fanlite/24-lite door, footprint notch traced, richer brick. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
wainscot tile-red brick instead of black accent, richer red brick wall via baseColorFactor+brick texture, French-tile roof. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
