---
nrhp_ref: 80000319
name: Lempster Meetinghouse
state: new-hampshire
county: sullivan
city: Lempster
address: Lempster St.
gers_id: 6ae0769d-6362-4b06-830c-b122d7406569
overture_version: 1
status: finished
held_reason: null
lon: -72.209940075
lat: 43.23889105
eave_height_m: 7.3
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000319
sculpt: sculpt.py
anchor:
  lon: -72.209940075
  lat: 43.23889105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000026e2adf36f0d52c0ebf8d456919e4540c2e0f5f46c0d52c0266daaee919e4540b044566d6d0d52c065a6b4fe969e45407fb4498f700d52c018f5ff60969e454091c31671700d52c043d6091e959e454055d6db0b710d52c055e5d6ff949e45404354e1cf700d52c014e81379929e454014d3e011700d52c03e95d39e929e454026e2adf36f0d52c0ebf8d456919e4540
  bbox:
  - -72.2100248
  - 43.2388104
  - -72.2097752
  - 43.238983
publishable: true
footprint_problem: too-big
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
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000319 — Lempster Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: confident (exact name, score72.3).

## Evidence (Section 7 read; Photos PDF viewed)

1794 meetinghouse moved 1822, originally rectangular 40x50ft, twin stairwell porches at gabled ends (later altered), five-bay frame, post height 24ft, hand-hewn pine timbers; south entrance five-panel double door with moulded cornice/pilasters flanked by three 6/6 sash each side, seven 6/6 above; north six 6/6 each floor plus pulpit window between floors; 1822 bell tower on western gabled end 12ft square, nomination claims 100ft overall, belfry/cupola spire/weathervane, tower three 6/6 windows and two panelled doors. Photos viewed: white clapboard, dark roof, tall west tower with arched belfry, Silver Mt Grange sign (lettering not modelled).

## Match decision

Chosen 6ae0769d exact name 'Lempster Meetinghouse' score72.3, 17.7m, 290.5m2; tower notch west + 15.7m body matches 50ft length. Confident. ML width overreaches 40ft body (modelled 12.2m wide inside outline).
Chosen GERS `6ae0769d-6362-4b06-830c-b122d7406569` v1, score 72.3, dist 17.7 m, area 290.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.209940075, 43.23889105), never the NRHP point (-72.20998384999996, 43.23912696600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 8°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 7.3 m / total 21.0 m. Eave 7.3m = documented 24ft post height; ridge 11.2m; tower/belfry/cupola to 21m by photo proportion (nomination 100ft overall claim not followed literally).
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.

## Judge reviews

# Judge review — 80000319 Lempster Meetinghouse
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Tower height is well under the nomination's claimed 100 ft overall; verify against photo proportion before raising.
footprintProblem: too-big

50x40 ft body, 12 ft square west tower, arched belfry, cupola and weathervane mast give the correct meetinghouse silhouette.
South seven-over-six bay rhythm with center double door and north pulpit window between floors are exact evidence matches.
White clapboard/dark roof correct; Grange sign lettering rightly omitted.
Exact-name footprint confident; ML width overreaches the 40 ft body modelled inside.
