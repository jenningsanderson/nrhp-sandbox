---
nrhp_ref: '76000375'
name: Evans House
state: arizona
county: maricopa
city: Phoenix
address: 1108 W. Washington St.
gers_id: 60278f6b-2c26-4a84-93f6-f2959a275d3d
overture_version: 3
status: finished
held_reason: null
lon: -112.08735232
lat: 33.44845844
eave_height_m: 5.6
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000375
sculpt: sculpt.py
anchor:
  lon: -112.08735232
  lat: 33.44845844
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000bf2264c595055cc07eeab35e67b9404001570d1d96055cc013aa8a5f67b940404218891a96055cc04713398e69b940406c216d8896055cc07192e68f69b94040e3827d8596055cc06a6d1adb6bb940405f8720bd97055cc0e7ea22e06bb940408906cebe97055cc0e14790a56ab94040236cd33398055cc00bc73da76ab94040b82baa3498055cc065e42cec69b94040ed5575a098055cc0f9a303ed69b9404017d522a298055cc0cb53b18c68b940401118eb1b98055cc0a1d4038b68b94040d0566f1e98055cc0cccfb29366b940407120240b98055cc03710dc9266b9404006e0fa0b98055cc03d015eb065b940401706d1ff97055cc019598d8065b94040d01154e897055cc097a8836165b94040d0e341c497055cc0c62c205965b940400684d6c397055cc0437c163a65b940404da9013997055cc05bbee43565b9404071f5ad2097055cc032b500c864b94040ee2d9bef96055cc0791f477364b94040602e98ae96055cc0c1b79f4264b940404274ad6296055cc06db9443f64b940405455682096055cc0f097608264b9404030c4a00296055cc0146e43d664b940409b04ca0196055cc097a8836165b940400745f30096055cc0baac78d965b94040b3017dc795055cc025eda1d865b94040bf2264c595055cc07eeab35e67b94040
  bbox:
  - -112.087441
  - 33.4483718
  - -112.0872663
  - 33.4486046
publishable: true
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000375 — Evans House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence
1893 Evans House 1.5-story brick Queen Anne approx 35x50ft, steep gabled hexagonal-asphalt roof pedimented gables shingled/half-timbered, side hipped bay roofs, onion dome over front entry porch, three chimneys, two dormers, belt courses (Section 7 + Photos). Front south. NPS Text+Photos fetched cache-first sequentially to cache-az8-4
(Photos placeholder for recent listings, photos embedded in Text; old-listing
Photos PDFs rendered and viewed where noted). Mapillary not used: NPS
text/photos sufficient, or substitute GetAsset text cited above.

## Match decision
Chosen GERS `60278f6b-2c26-4a84-93f6-f2959a275d3d` v3, score 54.2, dist 10.8 m,
area 268 m2, name Evans House. score54.2 dist10.8 name Evans House margin36.
Anchor = footprint ring vertex-mean (-112.08735232, 33.44845844), never NRHP point [-112.08715748599997, 33.44850235200005].
Held/identity: identity confident by name.

## Model / stages / palette / heights
1. Footprint-rooted massing/roof per nomination (frame u at 0 deg).
2. Flat dark strip-panel openings (trim backing, sub-panels <=1.1 m) only on
   modelled wall planes, regular documented rhythm; no openings on every wall.
3. Documented palette/TEXTURE brick, bands/porch/dormers/chimneys attached and
   seated; flat roofs pale inset behind parapets; accent dark glass only.
Heights eave 5.6 m / total 10.5 m. Gaps/inference flagged above;
unseen elevations follow documented rhythm only where stated.

## Judge reviews

# Judge — 76000375 (Maricopa, tranche az8-4)

Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: onion dome is stacked cone/cylinder/cone over a two-post porch and side hipped bay roofs/half-timbered pedimented gables are absent; dormers are south+east vs documented west pedimented/east hooded
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt. Evidence: cache-az8-4 nomination Section 7 text and photos (Photos PDF for old listings, photos embedded in Text for recent listings; GetAsset substitute labelled where used), README evidence/match/palette, sculpt.py build/openings, and front+opposite renders of candidate.gltf. Renderer ignores wall TEXTURE (walls read pale in render) and painter-sorts panelized walls, so materials are judged from sculpt.py palette/TEXTURE and bowtie shards are distinguished from opening geometry in code.

Critique: 1.5-story brick Queen Anne massing with steep gabled roof, rear gabled wing, south bay front, belt-course bands, three chimneys and two dormers matches Section 7; brick TEXTURE/palette and dark shingle roof, model bbox 16.4x25.8m vs footprint 16.2x25.7m, identity by name. Onion dome over the front entry porch is present as a bulbous stacked profile (not a spire) and attached to the porch, though fan detail over the steps and metal-shingle texture absent. East/west tall arch/rectangular openings regular, north/rear sparse, gable triangles plain wall without shingle/half-timber.

Regression/detail check: Regression/detail: opening rhythm regular, dormers/chimneys seated, onion-dome defining feature present in simplified form. candidate==stage-3 hash verified.
