---
nrhp_ref: '78001835'
name: Baca, Miguel E., House
state: new-mexico
county: valencia
city: Adelino
address: NM 47
gers_id: c17c4b69-092e-476a-97aa-1b045bb93515
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.73086153
lat: 34.71182483
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001835
sculpt: sculpt.py
anchor:
  lon: -106.73086153
  lat: 34.71182483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007e9065c1c4ae5ac0a7fd7b95215b414088049d5ac7ae5ac07e9873df205b4140acc612d6c6ae5ac0c8e64fc01b5b41402fa292dfc7ae5ac0c88a2b781b5b41407c56e3b6c7ae5ac02294ade4195b4140ef062c14c4ae5ac04c55dae21a5b41407e9065c1c4ae5ac0a7fd7b95215b4140
  bbox:
  - -106.7309493
  - 34.7117277
  - -106.7307177
  - 34.7119624
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001835 — Baca, Miguel E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

c.1895 adobe house/store 80x30ft, hard plaster, west side NM47 long axis to road, originally flat roof, 1920s hipped corrugated-metal roof superimposed (dormers later removed), two front entrances (store+residence), store double doors with transom flanked by windows at north end, long portales formerly both sides (east removed 1962, west remains), 15ft-square summer kitchen SW + winery NW. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `c17c4b69-092e-476a-97aa-1b045bb93515` v2, score 90.0, dist 0.0 m,
area 372.1 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90 on NM47; footprint wider than 80x30ft due to portal/additions merged.
Anchor = footprint ring vertex-mean (-106.73086153, 34.71182483), never the NRHP point
(-106.73081078899997, 34.71186243600005).
Footprint problem: merged portal/kitchen/winery width.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.37×24.81 m plan on footprint axes
   (u at 66.6°, front at +u), hip roof, eave 3.9 m / total 6.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: west portal, chimneys.

Heights: Eave 3.9/hip total 6.0m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Oversized hip over merged prism replaced by panelized hip on documented 24.4x9.1m mass; west portales (deck, posts, shed roof) restored; store double doors/transom flanked by windows at north end, residence door, regular long-face windows; summer kitchen + winery as separate lower masses.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Long faces filled to a seven-opening rhythm as box openings; store double doors gain their transom; portales posts/beam strengthened; summer kitchen and winery demoted in height and adobe-tan trim against the merged portal/addition width.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
