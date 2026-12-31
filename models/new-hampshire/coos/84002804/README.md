---
nrhp_ref: 84002804
name: Philbrook Farm Inn
state: new-hampshire
county: coos
city: Shelburne
address: North Rd.
gers_id: b398b035-fae5-4dab-b1ad-913ba39c36e0
overture_version: 4
status: finished
lon: -71.0520109
lat: 44.404413275
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002804
sculpt: sculpt.py
anchor:
  lon: -71.0520109
  lat: 44.404413275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009278793a57c351c0a61d4828c7334640ba4a77d759c351c0f33e8ee6c8334640e3c6889f5ac351c0f4305981c633464011ebe81354c351c0f69e2523c2334640e1ab675254c351c0d33e0c63c13346402af40bc050c351c0272f3201bf3346400c0c0f5050c351c0f1434a58c03346400766e0db4fc351c0746a1d0bc03346404ea214634fc351c044b2367cc1334640e2557b7d52c351c0b4a95f8ec3334640ac2814d852c351c0d8b38c79c23346400b5cc3b153c351c06d2bac0ac33346406adac53453c351c08a6c3189c4334640b79c4b7155c351c012eedf06c63346406975cd3f55c351c0e2218c9fc633464092335e0457c351c02f8b89cdc73346409278793a57c351c0a61d4828c7334640
  bbox:
  - -71.0524062
  - 44.4042665
  - -71.0517204
  - 44.4045685
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002804 — Philbrook Farm Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: confident.

## Evidence (Section 7 read; Photos PDF viewed)

Philbrook Farm Inn: large white-clapboard 5 segments E-W facing south, ca1834 2.5-story 5-bay farmhouse core, 1861/1906 east wing jutting ~10ft south, 1934 west dining wing gabled south, wide enclosed porch between projections before 1834 segment, 6/6 sash with shutters, dentils under eaves, dormers 7 west/4 central/10 east, chimneys 1 west+1 central+3 east, 1906 east open porch mansard roof+railing, bay window 2nd-story center east wing. Southern facade photo viewed.

## Match decision

Top b398b035 score35.4 dist4.6m area537.7, 56.6m E-W irregular outline = rambling inn segments; margin over 27.7m2 shed. Confident-ish (score>=34, point at building).
Chosen GERS `b398b035-fae5-4dab-b1ad-913ba39c36e0` v4, score 35.4, dist 4.6 m,
area 537.7 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.052010900, 44.404413275), never the NRHP point
(-71.05175277199999, 44.404398583000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -25°,
   56.6×14.1 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

5. Fix round stage-5 (judge 3.40, 13 of 21 dormers / no shutters): all 21 documented dormers now modelled — 7 west (on the east/west slopes, since the west wing's gable faces south), 4 central, 10 east at regular spacing with smaller sash to avoid crowding. Paired shutters added to every south-facade 6/6 sash on all three segments; dentil bracket rows added under each segment's south eave. Regression check: south window rhythm, five chimneys, porches and bay window retained; dormer sizes uniform per segment.

Heights eave 8.2 m / total 11.2 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84002804 Philbrook Farm Inn
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Only 13 of 21 documented dormers and no shutters; add dormers per segment (7W/4C/10E) and shuttered 6/6 sash.
footprintProblem: none

56.6m irregular outline at 4.6m fits the rambling five-segment inn; identity confident-ish.
West gabled dining wing, 1834 core, east wing jutting south, enclosed centre porch and east open porch are all massed.
South window rhythm is regular, but dormer counts per segment, shutters and dentils are under-modelled vs the facade photo.
East porch extends beyond the ML outline (documented, flagged); five chimneys and white clapboard/dark roof are correct.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: West-wing dormer placement on east/west slopes is inferred from count, and east porch extends beyond ML outline; verify dormer slopes against facade photo.
footprintProblem: none
All 21 documented dormers (7W/4C/10E) now modelled at uniform size/spacing, paired shutters on south 6/6 sash and dentil rows under eaves; five chimneys, porches and bay window retained.
South rhythm stays regular despite added dormers/shutters — no complexity regression.
Improvement vs prior mean 3.40 (+0.40); pass bar met.
