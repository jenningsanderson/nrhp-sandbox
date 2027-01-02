---
nrhp_ref: '80003734'
name: Rosebud Hotel
state: south-dakota
county: Todd
city: Rosebud
address: 7 Circle Dr.
gers_id: e3870120-e79c-4854-b218-9a7430fdeaab
status: held
held_reason: footprint oversize/merged vs documented square plan - identity unverified
footprint_problem: merged
lon: -100.85358698
lat: 43.23246282
eave_height_m: 6.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003734
sculpt: sculpt.py
anchor:
  lon: -100.85358698
  lat: 43.23246282
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': 'e3870120-e79c-4854-b218-9a7430fdeaab', 'version': 2, 'score': 31.1, 'distM': 8.9, 'areaM2': 341.5, 'height': 4.1906867027282715, 'floors': None, 'name': 'RST Communications Program', 'sources': ['OpenStreetMap', 'Microsoft ML Buildings'], 'evidence': ['dist 8.9m'], 'outline': [[-100.8535485, 43.2325743], [-100.8537263, 43.2325432], [-100.85366, 43.232342], [-100.8534822, 43.232373], [-100.8535179, 43.2324816], [-100.8535485, 43.2325743]], 'wkb_hex': '010300000001000000060000003143e389a03659c0ef31a2fec49d45400c8fa273a33659c01f74bff9c39d4540d1798d5da23659c05ebef561bd9d4540f62dce739f3659c099bc0166be9d45403dc38a09a03659c0fc7502f5c19d45403143e389a03659c0ef31a2fec49d4540', 'centroid': [-100.8536042, 43.2324581]})
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000060000003143e389a03659c0ef31a2fec49d45400c8fa273a33659c01f74bff9c39d4540d1798d5da23659c05ebef561bd9d4540f62dce739f3659c099bc0166be9d45403dc38a09a03659c0fc7502f5c19d45403143e389a03659c0ef31a2fec49d4540
  bbox: [-100.8537263, 43.232342, -100.8534822, 43.2325743]
quality:
  verdict: HELD
  score: 3.30
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: footprint oversize/merged vs documented square plan - identity unverified
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
publishable: false
---

# 80003734 - Rosebud Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 5, sha256 63f211d09500d7ea61519c59de6261731ebeee3184fcda19293076507850eda3, hash-verified equal to `rounds/stage-5.gltf`). Rounds 1-3 and 5 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **held** (HELD, mean 3.30, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`80003734-Text.pdf`, `80003734-Photos.pdf`; extracted text read, photo pages rendered and viewed). 1879 square 2-story frame hotel, facade west: hipped roof, centre + 2 interior rear chimneys, wood lap siding, stone foundation, 3 bays W/N/S both stories 6/6 sash, open front porch with shingled pediment over entrance, smaller south porch, 1-story rear (east) addition with windowed centre projection, twin entrances, bracketed canopies, roof deck walkway + exterior stair. MATCH: top candidate e3870120 named RST Communications Program, 341m2 rotated outline ~15x23m vs documented square plan - read as merged/oversize; square hotel + rear addition modelled centred in envelope. Held. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': 'e3870120-e79c-4854-b218-9a7430fdeaab', 'version': 2, 'score': 31.1, 'distM': 8.9, 'areaM2': 341.5, 'height': 4.1906867027282715, 'floors': None, 'name': 'RST Communications Program', 'sources': ['OpenStreetMap', 'Microsoft ML Buildings'], 'evidence': ['dist 8.9m'], 'outline': [[-100.8535485, 43.2325743], [-100.8537263, 43.2325432], [-100.85366, 43.232342], [-100.8534822, 43.232373], [-100.8535179, 43.2324816], [-100.8535485, 43.2325743]], 'wkb_hex': '010300000001000000060000003143e389a03659c0ef31a2fec49d45400c8fa273a33659c01f74bff9c39d4540d1798d5da23659c05ebef561bd9d4540f62dce739f3659c099bc0166be9d45403dc38a09a03659c0fc7502f5c19d45403143e389a03659c0ef31a2fec49d4540', 'centroid': [-100.8536042, 43.2324581]} `e3870120-e79c-4854-b218-9a7430fdeaab` v2, area 342 m2, distance 8.9 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `merged`.

## Stages

1 Massing: square 2-story main + rear addition/centre projection, hip roof, front+south porches. 2 Openings: 3-bay sash W/N/S, doors, addition windows, porch columns, entrance pediment, 3 chimneys. 3 Materials: foundation, porch/deck rails, exterior stair, steps.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 6.5 m, total 9.6 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 3.5, openings/bays 3.5, features 3.5, materials 3.0, footprint fit 2.5; mean 3.20; verdict **HELD** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Footprint oversize/merged (341m2 rotated ~15x23m, named RST Communications) vs documented square plan; square hotel centred in envelope is inference, render still reads rectangular; rear 1-story addition/deck/stair not legible from render viewpoint. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Main block squared to the documented square plan (12x12 m, was rectangular) and lap siding whitened with roof lightened; rear addition made legible — windowed centre projection, twin entrances set back either side on the east face with bracketed canopies, second-story doors overhead at the walkway ends with repeated canopies, roof-deck walkway rails on three sides and exterior stair with guard rail. Verified in a rear render (az -45) as well as the front render.png (az 135). Oversize/merged footprint identity remains unverified. Regression/detail: 3-bay rhythm, three chimneys, shingled pediment and south porch retained.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `63f211d09500d7ea61519c59de6261731ebeee3184fcda19293076507850eda3` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.30, HELD); stage-3 mean was 3.20. No index edits in this round.
