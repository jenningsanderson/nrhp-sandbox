---
nrhp_ref: '79001542'
name: Strong, J. P., Store
state: new-mexico
county: mora
city: Ocate
address: NM 21 and NM 120
gers_id: cec26e87-0d14-4be1-9210-2789b1858858
overture_version: 4
status: finished
held_reason: null
lon: -105.04868935
lat: 36.17530538
eave_height_m: 4.3
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001542
sculpt: sculpt.py
anchor:
  lon: -105.04868935
  lat: 36.17530538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000deba511a20435ac0b6d0df956e16424079e173cc1e435ac02e97e8876c164240103a8d591b435ac0a23fd9397216424074136ba71c435ac0bf38a74874164240deba511a20435ac0b6d0df956e164240
  bbox:
  - -105.0488344
  - 36.1751871
  - -105.0485443
  - 36.1754237
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001542 — Strong, J. P., Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

c.1906 long narrow dark-red unplastered adobe store, sandstone foundation, corrugated metal pitched roof, pressed-metal false front simulating stone with decorative cornice and 'J.P. Strong' sign, frame porch shading plate-glass display facade (orange/green paneled woodwork), recessed double glass-over-wood doors, two small windows under eaves each side, large doorway mid west wall, chimney rear. Photos 1-3 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `cec26e87-0d14-4be1-9210-2789b1858858` v4, score 35.7, dist 4.3 m,
area 276.2 m², name None, evidence ['dist 4.3m'].
Score35.7 dist4.3 at NM21/NM120 junction; long 27.1x10.0m plan matches long narrow store.
Anchor = footprint ring vertex-mean (-105.04868935, 36.17530538), never the NRHP point
(-105.04882063799994, 36.17531673700006).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.05×10.0 m plan on footprint axes
   (u at 45.4°, front at -u), gable_u roof, eave 4.3 m / total 6.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: false front + cornice, porch, chimney.

Heights: Eave 4.3/false-front total 6.6m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Pressed-metal false front (pale trim, stepped center to 7.35m) with cornice + sign panel/letter bars now hides gable; porch on 5 posts over plate-glass display windows + recessed double doors; dark-red unplastered adobe wall factor (was pale beige), brick texture.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Pressed-metal false front given dentil cornice, pilaster strips and a larger sign with taller letters in stone-grey trim (no longer a pale slab); plate-glass display enlarged as box openings with paneled bulkheads; porch posts and side windows strengthened; corrugated roof factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
