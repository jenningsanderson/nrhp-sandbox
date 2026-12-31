---
nrhp_ref: '92001864'
name: Ziebach County Courthouse
state: south-dakota
county: Ziebach
city: Dupree
address: Main St. between Second and Third Sts.
gers_id: 7e3dd3ba-6bea-415d-a18b-ca2366355e66
status: finished
held_reason: null
lon: -101.60236735000001
lat: 45.04709815
eave_height_m: 11.4
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001864
sculpt: sculpt.py
anchor:
  lon: -101.60236735000001
  lat: 45.04709815
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': '7e3dd3ba-6bea-415d-a18b-ca2366355e66', 'version': 1, 'score': 45.7, 'distM': 19.3, 'areaM2': 562.7, 'height': None, 'floors': None, 'name': 'Ziebach County Courthouse', 'sources': ['OpenStreetMap'], 'evidence': ['dist 19.3m', "name-sim 1.00 'Ziebach County Courthouse'"], 'outline': [[-101.6022315, 45.0472163], [-101.6025039, 45.0472159], [-101.6025032, 45.04698], [-101.6022308, 45.0469804], [-101.6022315, 45.0472163]], 'wkb_hex': '01030000000100000005000000bf47fdf58a6659c0482b082f0b864640998d846c8f6659c0f42cad2b0b86464010ef94698f6659c075c8cd700386464036a90df38a6659c0c9c6287403864640bf47fdf58a6659c0482b082f0b864640', 'centroid': [-101.6023674, 45.0470981]})
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000bf47fdf58a6659c0482b082f0b864640998d846c8f6659c0f42cad2b0b86464010ef94698f6659c075c8cd700386464036a90df38a6659c0c9c6287403864640bf47fdf58a6659c0482b082f0b864640
  bbox: [-101.6025039, 45.04698, -101.6022308, 45.0472163]
quality:
  verdict: PASS
  score: 3.90
  footprint_fit: 4.5
  massing_roof: 4.0
  openings_bays: 3.5
  features: 3.5
  materials: 4.0
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (stage 3, see JUDGE.md)
publishable: true
---

# 92001864 - Ziebach County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 3, sha256 3c144232209d24c5b8b9e2d49c5fe21b9853b26fd6914aef203321dd6d9bfc4d, hash-verified equal to `rounds/stage-3.gltf`). Rounds 1-3 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **PASS** (independent judge 2026-12-31), publishable true.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`92001864-Text.pdf`, `92001864-Photos.pdf`; extracted text read, photo pages rendered and viewed). Classical Revival 3-story brick courthouse facing west on Main St, centre of square block: 3-bay facade with slightly projecting centre bay as portico, stone pediment + entablature incised ZIEBACH COUNTY COURT HOUSE, flat brick piers paired outside/single inside with stone capitals/bases, rusticated podium 1st floor, stone entry surround with cornice on consoles + cartouche, metal balustrade, heavy stone cornice around sides, paired 6/6 windows with transoms (replaced smaller), side/rear plain. MATCH: top candidate 7e3dd3ba named Ziebach County Courthouse, 21.4x26.1m, accepted. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': '7e3dd3ba-6bea-415d-a18b-ca2366355e66', 'version': 1, 'score': 45.7, 'distM': 19.3, 'areaM2': 562.7, 'height': None, 'floors': None, 'name': 'Ziebach County Courthouse', 'sources': ['OpenStreetMap'], 'evidence': ['dist 19.3m', "name-sim 1.00 'Ziebach County Courthouse'"], 'outline': [[-101.6022315, 45.0472163], [-101.6025039, 45.0472159], [-101.6025032, 45.04698], [-101.6022308, 45.0469804], [-101.6022315, 45.0472163]], 'wkb_hex': '01030000000100000005000000bf47fdf58a6659c0482b082f0b864640998d846c8f6659c0f42cad2b0b86464010ef94698f6659c075c8cd700386464036a90df38a6659c0c9c6287403864640bf47fdf58a6659c0482b082f0b864640', 'centroid': [-101.6023674, 45.0470981]} `7e3dd3ba-6bea-415d-a18b-ca2366355e66` v1, area 563 m2, distance 19.3 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `none`.

## Stages

1 Massing: 3-story brick block, projecting centre bay, flat roof, stone entablature + pediment. 2 Openings: west 7-bay/centre-bay, side and rear window rhythms, paired entry. 3 Materials: rusticated podium bands, stone cornice/foundation, brick piers with capitals/bases, entry cornice/cartouche/balustrade, steps.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 11.4 m, total 12.7 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 4.0, openings/bays 3.5, features 3.5, materials 4.0, footprint fit 4.5; mean 3.90; verdict **PASS** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: West openings restored as tall paired 6/6 vs photos' smaller replacement casements in plywood infill (Section 7 documents both; choice defensible but note), rusticated podium bands read as heavy black lines, pediment/entablature inscription + cartouche/balustrade small. Full review, regression/detail pass and fixes in `JUDGE.md`.
