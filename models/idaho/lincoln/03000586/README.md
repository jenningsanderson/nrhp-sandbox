---
nrhp_ref: 03000586
name: Wood River Center Grange No. 87
state: idaho
county: lincoln
city: Shoshone
address: 375 W 4 Mile Rd.
gers_id: af0f09fd-6772-454c-9ca0-60a58f7f2bc6
overture_version: 4
status: finished
held_reason: null
lon: -114.47944324999999
lat: 43.00326256666667
eave_height_m: 4.1
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000586
sculpt: sculpt.py
anchor:
  lon: -114.47944324999999
  lat: 43.00326256666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ef84a80cad9e5cc0af2715e86e804540a6594524af9e5cc026a02ef76e8045401dd25e33af9e5cc09af7ee456a804540bd642d4fb19e5cc0117008556a8045405840fc57b19e5cc0b9d4528a67804540cb38fc24ad9e5cc0f562cd6d67804540ef84a80cad9e5cc0af2715e86e804540
  bbox:
  - -114.4795742
  - 43.0031564
  - -114.4793121
  - 43.0033864
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 03000586 — Wood River Center Grange No. 87

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed: one-story white drop-siding grange hall facing north, front two-thirds 1914 on stone foundation, rear third c.1930 addition, 1946 concrete-block ell west at rear slightly lower, hipped asphalt roof, recessed north entry flanked by two 1-over-1 sash with hoods, sign above door (lettering omitted), concrete stoop, east elevation four sash in original portion plus door and smaller sash in addition, west originally four sash interrupted by ell, metal chimney pipe east roof plane.

## Match decision

Chosen GERS af0f09fd-6772-454c-9ca0-60a58f7f2bc6 v4, score 90.0, dist 0.0 m, area 361.0 m2, Overture 2026-12-16.0. Point-in-footprint score 90; L-shaped 361 m2 outline matches main hall + west ell; footprint problem none.
Anchor = footprint ring vertex-mean (-114.47944324999999, 43.00326256666667), never the NRHP point
(-114.47941438899994, 43.00318943100007).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 4.1 m / total 6.4 m from nomination form,
documented dimensions and photo proportion.
Wall [0.86, 0.84, 0.79, 1], roof [0.34, 0.32, 0.3, 1], accent [0.08, 0.11, 0.14, 1], texture clapboard.
Gaps: Sign lettering omitted; ell windows from photo count.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: North entry, window hoods and sign board are barely readable on the front facade
footprintProblem: none
