---
nrhp_ref: 73000174
name: Weare, Gov. Meshech, House
state: new-hampshire
county: rockingham
city: Hampton Falls
address: Exeter Rd. (NH 88)
gers_id: ef1a87ce-f4a3-41fe-9009-d01890df1186
overture_version: 2
status: finished
lon: -70.8659529
lat: 42.91743136
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000174
sculpt: sculpt.py
anchor:
  lon: -70.8659529
  lat: 42.91743136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b827a3256ab751c06819f3846f7545403a45a22b6cb751c0d98c1d9e6f754540c29bdabe6cb751c0aeab13e1707545406273c4106fb751c0334ee89a6e754540b68e60996db751c0db28fc636b754540ffd0cc936bb751c0042ca85e6d7545406f8912e36bb751c05d154d0c6e7545405303722e6ab751c0d45f54f76d754540be439b2d6ab751c057105e166e75454094c4ed2b6ab751c03925c56c6e754540b827a3256ab751c06819f3846f754540
  bbox:
  - -70.8661539
  - 42.9173398
  - -70.8658537
  - 42.9175073
publishable: true
held_reason: null
footprint_problem: complex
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000174 — Weare, Gov. Meshech, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. 1723 rectangular 2-story frame clapboard house, gable roof, two interior chimneys, 5 bays wide originally 2 deep, rear wall moved out 1957 doubling rear tier, present rear 2-story service wing 1924-25, center west front door segmental pediment, black shutters in photo, white walls.

## Match decision

MATCH confident: score37.4 dist2.6m area217.5m2, main 13.2m 5-bay front + rear wing in footprint; next candidate 25.8m roof fragment rejected. Chosen GERS `ef1a87ce-f4a3-41fe-9009-d01890df1186` v2, score 37.4, dist 2.6 m, area 217.5 m².
Anchor = footprint ring vertex-mean (-70.8659529, 42.91743136), never the NRHP point [-70.86617663499999, 42.917420022000044].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round: main depth slimmed 13.9→10.4 m (5-by-2-bay with doubled rear tier) inside the L footprint with a lower connector to the service wing; columned flat porch replaced by segmental-pediment door surround with pilasters; white (trim) chimneys; dark shutters both floors; symmetric side fenestration both floors/sides. Awaiting re-judge; held.

Eave 5.8/total 8.8m from 2-story form + photo proportion; Overture ML height 4.15m rejected as inconsistent. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 73000174 Weare, Gov. Meshech, House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Main block is modelled 13.9 m deep (near-square) with a columned flat porch; slim depth to doubled rear tier, replace with segmental-pediment door surround, white chimneys/shutters both floors
footprintProblem: complex
5-bay white clapboard front, gable roof, two interior chimneys and rear service wing are the right ingredients.
But main rectangle depth equals its width, so silhouette is far bulkier than the photo's 5-by-2-bay house even allowing the 1957 rear-tier doubling.
Side fenestration is asymmetric by construction (left lower, right upper), shutters only on floor 1, chimneys dark accent vs white in photo.
L-shaped footprint is filled, yet allocation between main block and wing is not evidenced; held for massing, not identity.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Rear service wing/connector allocation inside the L footprint remains unevidenced and its long side is blank
footprintProblem: complex
Stage 5 fixes the prior largest discrepancy: main depth 13.9→10.4 m restores the 5-by-2-bay (doubled rear tier) silhouette, segmental-pediment surround replaces the columned porch, chimneys are white and dark shutters/symmetric side windows run both floors.
No regression vs stage 3 — window regularity and bay rhythm improve; improvement 3.00→3.80.
Held only on footprint complexity in labelling, not identity; footprint fit 3 keeps it at the pass bar.
