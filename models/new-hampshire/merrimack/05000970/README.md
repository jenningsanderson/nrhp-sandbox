---
nrhp_ref: 05000970
name: Stanley Tavern
state: new-hampshire
county: merrimack
city: Hopkinton
address: 371 Main St.
gers_id: 8d013502-b0cc-493b-9d57-e9665419b723
overture_version: 4
status: finished
lon: -71.6734454
lat: 43.1915841
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000970.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000970.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000970
sculpt: sculpt.py
anchor:
  lon: -71.6734454
  lat: 43.1915841
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006249b9fb1ceb51c01513e51c869845407cf31b261aeb51c02de521f884984540f8b2a3271beb51c012cab1ab7f984540a6a9aff817eb51c02b6edc627e984540d7d75f1b16eb51c09747ed3488984540dc018d8818eb51c06c0abf2f899845407c2766bd18eb51c03d169117889845400bb19f6a19eb51c07f33315d889845403a9160aa19eb51c0859a7c0e87984540e03c8b941ceb51c03d44a33b889845406249b9fb1ceb51c01513e51c86984540
  bbox:
  - -71.673644
  - 43.191357
  - -71.6732243
  - 43.1916866
publishable: true
held_reason: null
footprint_problem: unsure-match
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
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000970 — Stanley Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.
Identity: assumptive (merged footprint; tavern = NE five-bay block).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Stanley Tavern 1791, late Georgian/early Federal two-story wood-frame hip-roof centre-chimney tavern, rear one-story kitchen raised to two stories c.1800 with rear chimney, wood shingle roofs, weatherboard, 9/6 windows, north facade five second-story windows above four first-story, Georgian centre doorway five lights above eight-panel door, granite entry step. 1875 wing/porches demolished 2000, restored c.1800 appearance. Photo viewed (north front, hip roof, massive centre chimney, shed left).

## Match decision

Chosen GERS `8d013502-b0cc-493b-9d57-e9665419b723` v4, score 37.4, dist 2.6 m,
area 648.3 m², sources Microsoft ML Buildings.
Top 8d013502 score37.4 dist2.6m but 648.3m2 merged ML footprint (tavern+grocery/firehouse/south block); tavern modelled in NE portion u2.7..15.1 (12.4m five-bay front at v=12.6) with rear ell south to v=-3.3, rest of merged footprint not modelled. REJECTED 255a61f0 267.3m2 west trapezoid as grocery/shed ML blob. identity_held: assumptive merged-footprint subdivision.
Anchor = footprint ring vertex-mean (-71.6734454, 43.1915841), never the NRHP point
(-71.67355587999998, 43.191422773000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -15.6°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m. Eave 6.2m/hip ridge 9.0m from two-story form and photo proportion.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 05000970 Stanley Tavern
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Tavern subdivision of 648m2 merged footprint is unverified and neighbouring shed/grocery mass is omitted; document/verify NE block bounds.
footprintProblem: merged
Two-story hip-roof tavern, five upper/four lower north windows, centre Georgian door and massive centre chimney match photo.
Rear two-story kitchen ell and rear chimney present; weatherboard/wood-shingle palette plausible.
Regular bay rhythm, entablature and granite step present. Footprint fit penalised for merged ML blob, not identity (dist 2.6m).
