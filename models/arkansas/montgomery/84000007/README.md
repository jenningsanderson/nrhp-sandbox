---
nrhp_ref: '84000007'
name: Huddleston Store and McKinzie Store
state: arkansas
county: montgomery
city: Pine Ridge
address: AR 88
gers_id: 261356cd-e0cb-4f2f-8024-80d18618d9b2
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.90265562
lat: 34.58308135
eave_height_m: 4.0
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000007
sculpt: sculpt.py
anchor:
  lon: -93.90265562
  lat: 34.58308135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000048f36cfbc37957c0a6da029da44a4140d18ec0c4c47957c0ff0b5fbaa44a4140d1a5c9d6c47957c05971056fa34a4140b3b794f3c57957c06bdcf698a34a414041727cfec57957c0f47d82d5a24a414094111780c67957c053b4cde8a24a4140596c938ac67957c072153026a24a414011024ddfc67957c02a4fc532a24a41401d514601c77957c008c7d1c19f4a414031105f81c37957c0c0481e3e9f4a414019a07e61c37957c04ee3288aa14a4140c61451b8c37957c0071dbe96a14a414031e24c5dc37957c0830a58bca24a414048f36cfbc37957c0a6da029da44a4140
  bbox:
  - -93.9027713
  - 34.5829847
  - -93.9025491
  - 34.5831521
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000007 — Huddleston Store and McKinzie Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Huddleston Store (1912, larger) + McKinzie Store (1904, smaller, moved 1972 to north side of Huddleston, joined by rear addition): two one-story frame general stores, board-and-batten, steep tin/metal gable roofs, false fronts (Huddleston siding false front not above ridge, McKinzie stepped), full front porches with tin shed roofs (Huddleston on four square posts), double-door centre entrance flanked by pairs of double-hung windows (Huddleston), single panelled door flanked by one window each side (McKinzie), signage on false front/porch (lettering not modelled), rear lean-to feed room, stone/cinder foundation. Section 7 read; B&W photo of Huddleston front viewed.

## Match decision

Chosen GERS `261356cd-e0cb-4f2f-8024-80d18618d9b2` v2, score 0.0, dist 218.2 m,
area 267.0 m², sources OpenStreetMap, Microsoft ML Buildings.
score 0.0, dist 218.2 m from NRHP point (point ~220 m west, erroneous), area 267.0 m2, named 'Lum and Abner Museum and Gift Shop' in Overture/OSM; museum address 4562 AR-88 coordinate (34.582985,-93.902598) falls on this footprint - name/address convergence, identity_held. Unnamed 248 m2 building 45 m north rejected.
Anchor = footprint ring vertex-mean (-93.90265562, 34.58308135), never the NRHP point
(-93.90511906799998, 34.58335851600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×17.8 m frame (u at -5.1°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 4.0 m / total 6.8 m from nomination form and photo
proportion. Palette wall [0.72, 0.64, 0.52, 1], roof [0.55, 0.52, 0.48, 1], accent [0.35, 0.28, 0.2, 1], texture clapboard.
Gaps/inference: Identity held (NRHP point error; name/address convergence); two-store split within merged footprint inferred; arrangement/front orientation inferred from highway south. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 84000007 Huddleston Store and McKinzie Store

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: rear joining addition/lean-to feed room is missing (only a degenerate trim box) and McKinzie stepped false front is flat; both stores share one merged footprint
footprintProblem: complex

Identity: identity_held: NRHP point ~218 m erroneous; museum name/address coordinate convergence on 261356cd-e0cb-4f2f-8024-80d18618d9b2.

Critique: Larger Huddleston and smaller McKinzie frame stores with steep gable roofs, false fronts, sign band, full front porch roofs/columns, Huddleston double door with paired windows and McKinzie single door flanked by windows match Section 7/photo. Board-and-batten is generic clapboard texture. Regression/detail: openings regular, signage lettering omitted, no invented chimneys/dormers.
