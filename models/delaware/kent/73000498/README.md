---
nrhp_ref: '73000498'
name: Wheel of Fortune
state: delaware
county: kent
city: Leipsic
address: S of Leipsic off DE 9
gers_id: 4f461967-d308-4662-bf8d-e0b1fd38af01
overture_version: 4
status: held
lon: -75.51235293333333
lat: 39.21493593333333
eave_height_m: 6.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000498
anchor:
  lon: -75.51235293333333
  lat: 39.21493593333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bba6f6d8cce052c016bdf847849b4340daf68777cae052c01ed48f977f9b434016b94cf2c8e052c02f675b72819b4340639813b4c9e052c0b7e809f0829b43400a229c60c9e052c010768a55839b43409ef24300cbe052c080dd4488869b4340bba6f6d8cce052c016bdf847849b4340
  bbox:
  - -75.5125029
  - 39.2148313
  - -75.5122648
  - 39.2150431
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3804ca2-0170-4b09-a59d-9a4747e89fc5
  judge_agent: c5dcf4f0-eed5-4ceb-bfbb-49de42ad488d
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000498 — Wheel of Fortune

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1 (east front),3 (rear/side). 'five-bay, one-room-deep Georgian brick house with an east frontage. Laid in Flemish bond, the east facade is spanned by a box cornice..., a four-brick-wide belt course, and a water table... Protected by an extended portico, the center portal is surmounted by a transom... two-story rear wing, originally containing a kitchen and servants' quarters'. Photos show white-painted brick, dark shutters, gabled center portico, white chimneys, rear shed addition.

## Match decision

Top candidate accepted: point-in-footprint, score 90.0, dist 0.0 m, 235.9 m2. Polygon is merged main+rear wing+shed/rear addition (larger than documented blocks); decomposed as main block on +v (east front), two-story rear wing at south (+u) end extending west (-v), shed and rear strip filling the outline. Internal divisions inferred - flagged.
Chosen GERS 4f461967-d308-4662-bf8d-e0b1fd38af01 v4, score 90.0, dist 0.0 m,
area 235.9 m2, Overture height 3.7556560039520264, name None,
evidence ['point-in-footprint', 'dist 0.0m']. NRHP point [-75.51231906199996, 39.21490882300003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51235293333333, 39.21493593333333), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers/portico as documented.

Heights: eave 6.0 m, total 9.8 m. Main eave 6.0 m, ridge 8.8 m, chimneys 9.8 m (2 stories, Photo p.1); rear wing eave 5.4/ridge 7.6. Overture height 3.76 m not used.
Unseen elevations follow the documented bay rhythm; inferred divisions are
labelled in the sculpt.py docstring and match decision above.

## Stage 5 (fix round, HELD 3.10)
Judge's largest discrepancy: invented rear strip/shed rivalled main block; documented extended centre portico undersized and shutterless. Rear strip walls 3.4→2.5 m / shed roof 3.0–4.0→2.3–3.0 m and rear shed 2.8→2.4 m / roof 2.8–3.7→2.4–3.1 m, now clearly subordinate (merged-footprint decomposition still inferred/flagged). Portico enlarged (3.6×1.85 m, ridge 4.45 → 4.2×2.2 m, ridge 4.75), re-centred on the centre portal (was offset ~1 m), entablature + three slender front columns added; dark shutters added to the four east-front ground-floor sash (photo: ground floor shuttered, upper unshuttered). Regression check: five-bay rhythm unchanged/regular, no unevidenced complexity; render viewed — pedimented portico reads on front, rear masses lowered. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 73000498 Wheel of Fortune (separate critical judge, KJ2 retry)
Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Invented rear strip/shed mass filling the merged footprint rivals the main block, while the documented extended centre portico is undersized and shutterless.
footprintProblem: merged
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Five-bay east front, centre door with transom, belt course/water table/box cornice, white-painted brick, white chimneys and two-story rear wing are present and bays are regular. But dark shutters prominent in photos are absent, portico lacks its extended pedimented presence, main roof is steep, and decomposition of the merged main+wing+shed polygon (235.9 m2) into rear strip/shed volumes is inferred and over-dominant in render. Identity: confident as a building — point-in-footprint, dist 0 — but footprint is merged, so internal divisions are unverified.

## Re-judge stage 5 (separate judge KR6, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: The merged footprint's invented rear strip/shed decomposition remains unverified and still occupies a large plan area behind the main block, even though lowered.
footprintProblem: merged
Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Justification: Stage 5 improves the documented identity — rear strip/shed lowered to clearly subordinate heights, centre portico enlarged and re-centred with entablature and columns, and dark shutters added to the four east-front ground-floor sash (upper floor correctly unshuttered, as photographed); five-bay rhythm, transom, belt course/water table/box cornice, white-painted brick and white chimneys remain regular with no opening regression versus stage 3. Two defects cap the score: the portico at 4.2 m wide overshoots the photographed roughly one-bay portico and its centre column stands directly in front of the centre portal, and lowering the rear masses does not fix the underlying merged main+wing+shed polygon (235.9 m2) whose internal divisions are inferred — footprint fit therefore stays below the pass floor. Identity: confident as a building — point-in-footprint, dist 0 — but footprint is merged, so internal divisions are unverified. Candidate verified identical to rounds/stage-5.gltf and rendered for this re-judge.
