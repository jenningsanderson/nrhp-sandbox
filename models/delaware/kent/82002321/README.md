---
nrhp_ref: '82002321'
name: Peter Lofland House
state: delaware
county: kent
city: Milford
address: 417 N. Walnut St.
gers_id: 352be199-0442-483f-a457-cf2010f324bc
overture_version: 4
status: finished
lon: -75.42836764285714
lat: 38.9175844
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002321
anchor:
  lon: -75.42836764285714
  lat: 38.9175844
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001081d9f36bdb52c089dd2d7f74754340ed061be86bdb52c0f6cda21c717543403033c74d68db52c0e4bed53a717543405fce6c5768db52c0bfdc8200747543401730dc146adb52c0486469f1737543400b0ff5166adb52c095151e8f747543401081d9f36bdb52c089dd2d7f74754340
  bbox:
  - -75.4284639
  - 38.9175144
  - -75.4282412
  - 38.9176196
publishable: true
held_reason: null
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
  sculptor_agent: e7e658e8-bd0f-4c4a-8cd9-0114e031b611
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002321 — Peter Lofland House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text: "L-shaped, 2-story, 5-bay, center-hall house built about 1880... brick... painted yellow... mansard roof... dormers, three in the front and two on each side... box cornice has ornate decorative brackets... porch, which covers the center three bays... half hip roof as does the south side projecting bay... rear wing... two stories and also a mansard roof with a single dormer on each side." Photo: front/south with porch, bay, shutters, retaining wall.
No Mapillary used; NPS text/photos sufficient (cache-K6).

## Match decision

Top candidate chosen: score 39.7, dist 0.3 m, area 198.5 m2, height 4.68 m. Identity moderately confident: NRHP point essentially on this footprint, L-plan main+rear wing fits text; southern candidate abf11025 (36.3, 3.7 m, 140.3 m2) rejected as neighbouring house (point would sit at its north edge). 1-story L-infill wing in text is absent from footprint and omitted.
NRHP point [-75.42838728099997, 38.91751269700006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.4283676, 38.9175844), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/dormers per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porch/chimneys as documented.

Form: Yellow-painted brick 5-bay mansard house, center porch, south bay, dormers 3+2+2, mansard rear wing.
Heights: eave 6.2 m, total 10.0 m. Eave 6.2 m, mansard top 10.0 m from Photo (2-story + dormered mansard); Overture height 4.68 m is not total, unused.
Unseen elevations follow the documented bay rhythm.

## Uncertainties

North/rear openings inferred; mansard concavity approximated; L-infill omitted; anchor unverified.

## Stage 5 fix (2026-12-30)
Judge's largest discrepancy addressed: both mansards rebuilt as true two-slope
mansards — steep dormer-pierced lower slope, trim curb at the break
(main 8.35 m, rear wing 7.95 m), shallow upper slope, small flat cap only —
replacing the straight steep hips with flat top boxes. Rear dormer heads
lowered below the break. Render checked: two-slope silhouette and dormer
rhythm legible, windows still regular, no added complexity. Candidate copied
to `rounds/stage-5.gltf`; held status unchanged pending re-judge.

## Judge reviews

# Judge KJ10 — 82002321 Peter Lofland House (independent, did not sculpt)
Final scores: 3.0/3.5/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Defining mansard roofs are straight steep hips with flat top boxes, lacking the mansard's steep lower slope, shallow upper slope and dormer-pierced silhouette.
footprintProblem: none
Justification: Massing/roof 3.0 — L-plan 2-storey main block plus 2-storey rear wing and south projecting bay correct in plan, but both mansards read as pyramidal hips in render. Openings/bays 3.5 — regular 5-bay centre-hall facade, south bay windows and inferred side/rear rhythm; no irregular-window regression. Features 3.5 — dormers 3 front/2 each side/1 each rear-wing side, bracketed box cornice, centre-3-bay porch, shutters and chimney present, though porch posts/brackets simplified. Materials/color 3.5 — yellow-painted brick palette/texture and dark roof per text (renderer tan default noted). Footprint fit 3.5 — 198.5 m2 L footprint at 0.3 m fits main+rear wing; documented 1-storey L-infill absent from footprint and omitted.
Identity: Moderately confident — NRHP point essentially on footprint, L-plan fits text, southern neighbour correctly rejected; anchor unverified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Shallow upper mansard slopes read as broad floating plates and dormers are small against the lower slope; documented 1-storey L-infill remains omitted.
footprintProblem: none
Justification: Candidate == rounds/stage-5.gltf (md5 verified), rendered and compared with cache-K6 text/photo. Stage-5 fix addressed the prior largest discrepancy: both mansards are now true two-slope forms — steep dormer-pierced lower slope, curb at the break, shallow upper slope, small cap — replacing straight steep hips with flat-top boxes; rear dormer heads below the break — massing/roof 3.5. Openings 3.5: regular 5-bay centre-hall facade, south bay windows, inferred side/rear rhythm, no irregular-window regression. Features 3.5: dormers 3 front/2 each side/1 each rear-wing side, bracketed cornice, centre-3-bay porch, shutters, chimney; porch/bracket detail simplified. Materials 3.5: yellow-painted brick, dark mansard. Footprint 3.5: L footprint at 0.3m fits main+rear wing; L-infill absent from footprint and omitted, anchor unverified. Regression: no complexity without evidence; upper-slope plate look is the remaining silhouette weakness. Identity: moderately confident (NRHP point essentially on footprint, L-plan fits, southern neighbour rejected).
