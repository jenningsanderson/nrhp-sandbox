---
nrhp_ref: '71000112'
name: Rosson, Dr. Roland Lee, House
state: arizona
county: maricopa
city: Phoenix
address: 139 N. 6th St.
gers_id: cb02d3ce-02ad-4a58-9b2a-a18b9ec53018
overture_version: 2
status: held
held_reason: identity_held reassignment by name convergence
lon: -112.0659217
lat: 33.45020788
eave_height_m: 7.2
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000112
sculpt: sculpt.py
anchor:
  lon: -112.0659217
  lat: 33.45020788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a0000006d3cd86237045cc08bd9379c9eb94040a988d34936045cc0ded7929f9eb940403e48aa4a36045cc0d8e610829fb94040d207814b36045cc0317491e79fb94040d207814b36045cc031d0b52fa0b94040c6e6994d36045cc0e3d011afa1b940401a6f2bbd36045cc04e113baea1b940401a6f2bbd36045cc024c09fd0a1b94040d8c4b8d136045cc024c09fd0a1b94040aefd536037045cc0fb40f2cea1b94040795dbf6037045cc0c56faf71a2b94040efa18ed838045cc0ddb17d6da2b940405a10cafb38045cc024d40ca9a2b94040835ec99f39045cc09519259ea2b940403c0b8c063a045cc083f6eae3a1b94040a74bb5053a045cc007c1994ea1b94040a174d8333a045cc07201c34da1b940400cb501333a045cc03d92dcaba0b9404077f52a323a045cc0eadb3818a0b94040ee563b2f3a045cc026b8a2de9db940405afc5c2338045cc062742fe69db94040efbb332438045cc06d6468869eb94040dd2230d637045cc097e315889eb9404013c3c4d537045cc0740d33349eb94040a2dc6c6237045cc09d8ce0359eb940406d3cd86237045cc08bd9379c9eb94040
  bbox:
  - -112.0660524
  - 33.4501303
  - -112.0658135
  - 33.4502765
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held reassignment by name convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000112 — Rosson, Dr. Roland Lee, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1892 Eastlake Victorian Rosson House, brick masonry, veranda lattice/spindle porch three sides west front, paired round-arch windows brick trim/quoins, third story dormers/A-roofs, hexagonal turret shingled steep roof, copper main roof, four chimneys (Section 7 + Photos viewed). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `cb02d3ce-02ad-4a58-9b2a-a18b9ec53018` v2, score 15.8, dist 45.8 m,
area 301 m2, name Rosson House. REASSIGNED by name: Rosson House 45.8m; nearest Haustgen Duplex/Stevens rejected wrong identity.
Anchor = footprint ring vertex-mean (-112.06592170, 33.45020788), never NRHP point [-112.06616568199996, 33.44972727800007].
Held/identity: identity_held reassignment by name convergence.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 7.2 m / total 12.5 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 71000112 (Maricopa, tranche az8-4)

Scores: 4/4/4/3.5/3 = 3.70
Verdict: PASS
Largest discrepancy: reassigned identity by name convergence (45.8m, score 15.8) caps footprint fit; veranda is modelled on west+south only, without lattice/spindle ornament, and only two of four chimneys
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Eastlake Victorian massing reads: brick TEXTURE/red-brown palette, steep gable main block, hexagonal turret with steep shingled cone roof at the corner (turret, not a spire), paired round-arch strip-panel windows west/south, south dormers seated on the roof slope, and wraparound veranda porches west and south with columns/rails. Model bbox 22.5x15.7m vs footprint 22.2x16.2m. North/east secondary elevations sparse, copper main roof is grey-brown, quoins/brick trim and spindle lattice absent, turret windows absent.

Regression/detail check: Regression/detail: arch-window rhythm regular, dormers attached, turret/veranda defining features present. Reassignment cap applied. candidate==stage-3 hash verified.
