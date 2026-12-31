---
nrhp_ref: 74000197
name: Gov. John Langdon Mansion
state: new-hampshire
county: rockingham
city: Portsmouth
address: 143 Pleasant St.
gers_id: 10ab1f72-a912-4aa3-90fa-46adafce0ac9
overture_version: 2
status: finished
lon: -70.75585349
lat: 43.07530548
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000197
sculpt: sculpt.py
anchor:
  lon: -70.75585349
  lat: 43.07530548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008588e5e063b051c02b830fcaa08945404b1a48bc61b051c0574277499c894540349c32375fb051c067bb9dd89e894540fe82386a60b051c0e979dc5ca1894540e891f58a5db051c0ed444948a4894540ff2c4c955eb051c0b76dce77a6894540dcb529c35db051c06383e04ca78945404d3dc1b45eb051c020466348a98945403409281e61b051c03f7febd4a6894540e7cd3c1460b051c00b163da6a48945408588e5e063b051c02b830fcaa0894540
  bbox:
  - -70.7560961
  - 43.075082
  - -70.7557094
  - 43.0754786
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000197 — Gov. John Langdon Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1784 2.5-story 5-bay Georgian mansion, wings extending rear, Corinthian corner pilasters, nine-panel door with sidelights/four engaged columns/rectangular transom, portico with balustrade railing, modillioned cornices/lintels, scrolled-pediment dormers, hip roof with captain's walk. Photos: white clapboard, dark shutters, 3 front dormers, two tall chimneys, bay window on side, balustraded roof deck.

## Match decision

confident reassignment: REJECTED top e6747377 ML fragment 149.3m2 east (neighbor/fragment, no name) and ceb68414 south house; chosen 10ab1f72 named 'Governor John Langdon House' 544.4m2 score55.5 dist14.5, complex plan with rear wings matching text; NRHP point offset east of footprint.
Chosen GERS `10ab1f72-a912-4aa3-90fa-46adafce0ac9` v2, score 55.5, dist 14.5 m, area 544.4 m².
Identity: confident (named footprint, top rejected).
Anchor = footprint ring vertex-mean (-70.755853490, 43.075305480), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 56°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.

Heights eave 7.4 m / total 10.6 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 74000197 Gov. John Langdon Mansion
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Captain's walk is a single rail line and rear wings are under-fenestrated; build balustraded roof deck rectangle and wing openings
footprintProblem: complex
2.5-story 5-bay Georgian main block, hip roof, three scrolled dormers, two tall chimneys, portico with balustrade and side bay match photo/text.
Corner pilaster boxes, cornice band, dark-shutter palette and regular sash rhythm are present; window regularity is clean, no regression.
Long rear wings (to u=-24) are sparsely windowed with a blank gable end, and model underfills the footprint's v extent, hence footprint 3/complex.
Named-footprint reassignment over the ML fragment is well evidenced.
