---
nrhp_ref: '93000784'
name: Snyder, L. E., House
state: south-dakota
county: Sully
city: Onida
address: Jct. of Cedar and Sixth Sts.
gers_id: d5973ebb-0a13-4769-8d44-fc1d48bea025
status: held
held_reason: merged house+garage footprint - identity/split unverified
footprint_problem: merged
lon: -100.065634925
lat: 44.7052329
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000784
sculpt: sculpt.py
anchor:
  lon: -100.065634925
  lat: 44.7052329
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': 'd5973ebb-0a13-4769-8d44-fc1d48bea025', 'version': 2, 'score': 29.9, 'distM': 10.1, 'areaM2': 291.5, 'height': 2.6187386512756348, 'floors': None, 'name': None, 'sources': ['OpenStreetMap', 'Microsoft ML Buildings'], 'evidence': ['dist 10.1m'], 'outline': [[-100.0654976, 44.7052938], [-100.0657739, 44.7052919], [-100.0657722, 44.705172], [-100.065496, 44.7051739], [-100.0654976, 44.7052938]], 'wkb_hex': '01030000000100000005000000db7dd81c310459c029893611475a46408b5bbba3350459c01d514601475a46401aff999c350459c007077b13435a464034812216310459c0133f6b23435a4640db7dd81c310459c029893611475a4640', 'centroid': [-100.0656349, 44.7052329]})
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000db7dd81c310459c029893611475a46408b5bbba3350459c01d514601475a46401aff999c350459c007077b13435a464034812216310459c0133f6b23435a4640db7dd81c310459c029893611475a4640
  bbox: [-100.0657739, 44.705172, -100.065496, 44.7052938]
quality:
  verdict: HELD
  score: 3.40
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 4.0
  held_reason: merged house+garage footprint - identity/split unverified
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
publishable: false
---

# 93000784 - Snyder, L. E., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 5, sha256 9b04566e020afc086dd395d136303408e341266c212ebe465e04b59cec7f9488, hash-verified equal to `rounds/stage-5.gltf`). Rounds 1-3 and 5 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **held** (HELD, mean 3.40, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`93000784-Text.pdf`, `93000784-Photos.pdf`; extracted text read, photo pages rendered and viewed). 1911 brick American Foursquare, facade west on Sixth St, NE corner Sixth/Cedar: screened wraparound porch front+north, medium-pitch hipped roof, flared eaves with Craftsman brackets, arched Colonial Revival dormer west, north pedimented gable with bullseye window, 2-story octagonal bay south, rear balustrade, detached brick garage (contributing). MATCH: top candidate 0efa4f17 (32x8m strip, point-in) rejected as implausible house plan; candidate #1 d5973ebb (22x13.5m, 10.1m) chosen, read as house (west) + garage (east) merged. Identity unverified, held. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': 'd5973ebb-0a13-4769-8d44-fc1d48bea025', 'version': 2, 'score': 29.9, 'distM': 10.1, 'areaM2': 291.5, 'height': 2.6187386512756348, 'floors': None, 'name': None, 'sources': ['OpenStreetMap', 'Microsoft ML Buildings'], 'evidence': ['dist 10.1m'], 'outline': [[-100.0654976, 44.7052938], [-100.0657739, 44.7052919], [-100.0657722, 44.705172], [-100.065496, 44.7051739], [-100.0654976, 44.7052938]], 'wkb_hex': '01030000000100000005000000db7dd81c310459c029893611475a46408b5bbba3350459c01d514601475a46401aff999c350459c007077b13435a464034812216310459c0133f6b23435a4640db7dd81c310459c029893611475a4640', 'centroid': [-100.0656349, 44.7052329]} `d5973ebb-0a13-4769-8d44-fc1d48bea025` v2, area 292 m2, distance 10.1 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `merged`.

## Stages

1 Massing: brick foursquare house west + detached garage east in merged footprint, hip roof, wraparound porch, octagonal bay. 2 Openings: sash, dormer, north pediment gable + bullseye, porch columns, garage entry, chimney. 3 Materials: foundation, porch rails, eave brackets, trellis, rear balustrade, steps.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 6.6 m, total 9.4 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 3.0, openings/bays 3.5, features 3.0, materials 4.0, footprint fit 2.5; mean 3.20; verdict **HELD** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Merged house+garage footprint (candidate #1, top strip rejected) identity unverified; house elongated, screened wraparound porch/north pedimented gable+bullseye/arched dormer/flared bracketed eaves weak or not legible in render. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

West dormer rebuilt arched (barrel arch roof + arch window); north pedimented gable projected with pediment face and recessed bullseye; flared eave skirt added under the hip with soffited bracket rows on all sides; screened wraparound porch built front and north (dark screen panels with frames, entry gap, rails retained); octagonal south bay kept with angled-facet windows; trellis panels moved to either side of the garage entrance. Merged house+garage footprint split remains unverified. Regression/detail: az -45/180 checked, brick/bay/chimney retained, windows regular.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `9b04566e020afc086dd395d136303408e341266c212ebe465e04b59cec7f9488` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.40, HELD); stage-3 mean was 3.20. No index edits in this round.
