---
nrhp_ref: '84002929'
name: Buffington Hotel
state: oklahoma
county: adair
city: Westville
address: Main St.
gers_id: 440a6eed-79a7-4a5d-942e-0110a1e2dbc9
overture_version: 2
status: finished
held_reason: null
lon: -94.56833904
lat: 35.99367476
eave_height_m: 7.8
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002929
sculpt: sculpt.py
anchor:
  lon: -94.56833904
  lat: 35.99367476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000051f1248e61a457c07bffd59931ff41404546072461a457c0fafe17192eff4140898c58d55ca457c02f54596f2fff41405f97e13f5da457c0b05417f032ff414051f1248e61a457c07bffd59931ff4140
  bbox:
  - -94.5684543
  - 35.9935943
  - -94.5681661
  - 35.993742
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 84002929 — Buffington Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + 2 photos viewed: ca.1910 two-story red brick Plains Commercial hotel, corner (SE) detailing repeated south+east, corbelled corner pilaster above parapet, two 2nd-story pilasters with corbelled stops outlining corner section, window arcading/brick relieving arches in entablature, continuous stone lintels, 8 bays south 2nd story / 5 bays east, 1st floor 5 round-arched bays south / 3 east connected by relieving arches, cutaway SE corner filled plate glass, 3 entrances south 1 west, north attached 1-story concrete block (not modelled). Frame u ENE, south front=-v, east end=+u.

## Match decision

Chosen GERS `440a6eed-79a7-4a5d-942e-0110a1e2dbc9` v2, score 58.1, dist 6.9 m,
area 290.0 m², sources OpenStreetMap, Microsoft ML Buildings. named candidate score 58.1 dist 6.9m name-sim 1.00, margin 33.1; 24.3x12.0m. Opera Block footprint (23.5) rejected here - it is the neighbouring ref 84002934.
Anchor = footprint ring vertex-mean (-94.56833904, 35.99367476), never the NRHP point
(-94.56832490199997, 35.99354705500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 10.7°,
   u -9.7..14.5 m, v -7.2..4.8 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.8 m / total 8.7 m from nomination form and photo
proportion. Palette WALL [0.52, 0.26, 0.2, 1] / ROOF [0.38, 0.35, 0.33, 1] / ACCENT [0.85, 0.8, 0.7, 1],
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84002929 Buffington Hotel
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: cutaway SE corner plate glass and corbelled corner pilaster/arcading simplified; north block correctly excluded.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story red brick corner hotel, 8-bay south/5-bay east rhythm, round-arch ground bays and stone lintels present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: corner pilaster present; arched openings regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
