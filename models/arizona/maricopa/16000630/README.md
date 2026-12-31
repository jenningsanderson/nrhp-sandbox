---
nrhp_ref: '16000630'
name: Regency House
state: arizona
county: maricopa
city: Phoenix
address: 2323 N. Central Ave.
gers_id: 602b0eed-0604-4ab1-bad2-045ed5523681
overture_version: 2
status: finished
held_reason: null
lon: -112.07311412
lat: 33.47381185
eave_height_m: 68
total_height_m: 71.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000630
sculpt: sculpt.py
anchor:
  lon: -112.07311412
  lat: 33.47381185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000a397ace5a9045cc034d769a4a5bc4040509951e2a9045cc08ca03193a8bc4040f661bd51ab045cc0745e6397a8bc4040c0c12852ab045cc03f4ba13da8bc404054089a85ac045cc09249fc40a8bc40408aa82e85ac045cc0c85cbe9aa8bc404048ca7102ae045cc0b01af09ea8bc4040122add02ae045cc0984eeb36a8bc4040f452b131af045cc0eb4c463aa8bc404029f34531af045cc003194ba2a8bc4040f8ef0bf9b1045cc03fd5d7a9a8bc4040c34f77f9b1045cc0984eeb36a8bc40400a1346b3b2045cc0578d6f39a8bc40405d11a1b6b2045cc0583dbbd7a4bc4040226fb9fab1045cc02fbe0dd6a4bc4040b72e90fbb1045cc0e73f5a52a4bc4040164ed2fcb1045cc0893d59d6a2bc4040756d14feb1045cc0f53b03d9a1bc404078263449ac045cc054443cc8a1bc4040900cdefcab045cc0bf8465c7a1bc4040c1f572e9a9045cc0ad4786c1a1bc4040f69507e9a9045cc08f8aff3ba2bc4040a3b15131a9045cc0d14b7b39a2bc404050b3f62da9045cc00b58bca2a5bc4040a397ace5a9045cc034d769a4a5bc4040
  bbox:
  - -112.0734078
  - 33.4736864
  - -112.0728259
  - 33.4738972
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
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

# 16000630 — Regency House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
Regency House Brutalist 21-story, 177x69ft, 235ft high, white smooth concrete piers/slabs becoming balconies, exposed-aggregate patterned panels, recessed entries, west porte-cochere canopy 12x15x25ft on columns (Section 7). NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `602b0eed-0604-4ab1-bad2-045ed5523681` v2, score 115.0, dist 0.0 m,
area 1130 m2, name Regency House. score115 point-in+name Regency House; footprint 1130m2 matches 54x21m.
Anchor = footprint ring vertex-mean (-112.07311412, 33.47381185), never NRHP point [-112.07310499999994, 33.47373900000008].
Held/identity: identity confident; Overture height 10.6 rejected vs documented 71.6m.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE concrete, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 68 m / total 71.6 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 16000630 (Maricopa, tranche az8-4)

Scores: 4/4/3.5/4/4 = 3.90
Verdict: PASS
Largest discrepancy: irregular plan is modelled as a rectangle and east/west ends are sparse; balconies read as full-width slab strips rather than individual cantilevered balconies
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: 21-story Brutalist slab at documented 71.6m total (Overture 10.6m correctly rejected), white concrete TEXTURE/palette, 20 floors of regular floor-to-ceiling strip-panel openings north/south with pier slabs and balcony strips, penthouse block, pale flat roof inset, and west porte-cochere canopy on columns. Model bbox 50.1x23.7m vs footprint 54.0x23.3m (east end short, porte-cochere reaches west edge). Exposed-aggregate patterned panels are not differentiated from smooth piers, recessed entry is a single west panel, end elevations blank apart from entry.

Regression/detail check: Regression/detail: opening/balcony rhythm highly regular, no bowtie geometry in code (painter shards only at this tri count), no invented signage. candidate==stage-3 hash verified.
