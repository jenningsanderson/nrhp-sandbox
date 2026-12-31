---
nrhp_ref: '12000493'
name: First Presbyterian Church of Peoria
state: arizona
county: maricopa
city: Peoria
address: 10236 N. 83rd Ave.
gers_id: 2c6512a3-e1ab-4c8f-bcea-f33d9a9cbfaa
overture_version: 3
status: held
held_reason: identity_held reassignment by name
lon: -112.23805515
lat: 33.57807249
eave_height_m: 4.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000493
sculpt: sculpt.py
anchor:
  lon: -112.23805515
  lat: 33.57807249
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005d8d47043e0f5cc04828c7aefec940400a8fec003e0f5cc079420af9fbc94040c3b7b06e3c0f5cc0f6bf12fefbc940408e171c6f3c0f5cc04f1f813ffcc940408e171c6f3c0f5cc0d8028c78fcc940405f82aed83a0f5cc05580947dfcc94040f44185d93a0f5cc0d8440b75fdc9404006c71b4f3a0f5cc001c4b876fdc940402425e2523a0f5cc011233aba00ca4040a59e05a13c0f5cc06b2684b300ca4040db3e9aa03c0f5cc07dab1a2900ca404099c239d93c0f5cc07d4ff6e0ffc94040db83b5d63c0f5cc04e41237dffc94040e7a49cd43c0f5cc0836e8a22ffc94040823b50a73c0f5cc0a78c24e6fec94040b7dbe4a63c0f5cc0c5a5cfb3fec940405d8d47043e0f5cc04828c7aefec94040
  bbox:
  - -112.2381602
  - 33.5780021
  - -112.2379339
  - 33.5781472
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held reassignment by name
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000493 — First Presbyterian Church of Peoria

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1899 Late Gothic Revival red brick, original 24x36ft sanctuary, 1921 cross-gable annex 20x42ft with vestibule rising to shingled bell tower, 1998 rear addition, pointed-arch stained glass, louvered vents (Section 7). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `2c6512a3-e1ab-4c8f-bcea-f33d9a9cbfaa` v3, score 17.2, dist 78.4 m,
area 254 m2, name Peoria Presbyterian Church. REASSIGNED by name convergence: named Peoria Presbyterian Church 78.4m score17.2; nearest houses rejected (wrong identity, residential scale).
Anchor = footprint ring vertex-mean (-112.23805515, 33.57807249), never NRHP point [-112.23709479899998, 33.57796087300005].
Held/identity: identity_held reassignment by name; tower position inferred at annex front.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 4.6 m / total 11.5 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 12000493 (Maricopa, tranche az8-4)

Scores: 3.5/4/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: reassigned identity by name convergence (78.4m, score 17.2) caps footprint fit, and sanctuary/annex gables are parallel rather than the documented cross-gable annex; tower position is inferred
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: Red-brick TEXTURE, grey shingle roofs, tall pointed-arch (gothic) strip-panel stained-glass openings on east/north/south and a shingled pyramid bell tower with finial read as the Late Gothic Revival church. Model bbox 21.1x16.3m matches footprint bbox 21.0x16.0m, though combined rects overfill the documented 24x36ft sanctuary + 20x42ft annex. West/rear elevation is sparse/blank, louvered vents are a single gothic panel in the tower, and roof intersections/tower base show painter shards; openings themselves are regular in sculpt.py. Accent is dark blue-grey glass, not accent-black ornament.

Regression/detail check: Regression/detail: gothic bay rhythm regular, tower is a pyramid cap not a spire/statue confusion, no invented signage. Reassignment cap applied. candidate==stage-3 hash verified.
