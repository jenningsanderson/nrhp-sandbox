---
nrhp_ref: '09000107'
name: Hawarden City Hall, Fire Station and Auditorium
state: iowa
county: Sioux
city: Hawarden
address: 715 Central Ave.
gers_id: 74c21ea1-c991-4554-8c83-3e42f4b93bed
status: finished
held_reason: null
footprint_problem: "CHECKED minor: merged main-block+entrance-wing outline 34.2x15.8m fits 50x90ft block+wing; split/stair extent estimated; Overture height disregarded. No identity conflict."
lon: -96.48483787
lat: 42.99366665
eave_height_m: 9.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000107
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 3.5, openings_bays: 4.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: "CHECKED minor: merged main-block+entrance-wing outline 34.2x15.8m fits 50x90ft block+wing; split/stair extent estimated; Overture height disregarded. No identity conflict."
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.48483787
  lat: 42.99366665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000003f0e9425041f58c0b96bae3f2e7f454004691030041f58c02da40dd1327f454036c016050b1f58c0817456b0327f45403cc505fb0a1f58c00c3cf71e2e7f45403f0e9425041f58c0b96bae3f2e7f4540
  bbox: [-96.4850476, 42.993595, -96.4846281, 42.9937383]
publishable: true
---

# 09000107 - Hawarden City Hall, Fire Station and Auditorium

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final script = stage 3).
Rounds `rounds/stage-1.gltf` massing, `stage-2.gltf` openings/features,
`stage-3.gltf` materials/refinement. `render.png` via `pipeline/render_gltf_png.py`.
Nomination Text/Photos cache-first from hidden_files/iowa-2026-12-31/nps-cache/;
Mapillary not used. Index/county README untouched (coordinator's). Status: **finished** (independent judge 2026-12-31, mean 3.60, PASS; see JUDGE.md).

## Evidence
Sec.7: 1918 Steele; 50x90 ft main block + east entrance wing, flat roofs, brick/cast-concrete, main floor 10 ft up via divided stairs, 5 arched east windows, plaques, north fire doors (east lower), flagpole. Photos not digitized.

## Match decision
Assumptive nearest 74c21ea1 accepted on size/orientation: 34.2x15.8 m = 90-ft block + wing. **footprintProblem: merged block+wing outline, split/stair extent estimated; Overture height 3.09 m disregarded.**

## Stages
1. Massing/footprint lock. 2. Openings/identity features. 3. Materials/refinement (candidate).

## Gaps
No photo; divided-stair geometry simplified to one flight; flagpole height estimated; window counts north/south estimated.

## Independent judge (2026-12-31, did not sculpt)
Mean 3.60 — massing 3.5, openings 4.0, features 3.5, materials 3.5, footprint 3.5; verdict PASS. footprint_problem checked: CHECKED minor: merged main-block+entrance-wing outline 34.2x15.8m fits 50x90ft block+wing; split/stair extent estimated; Overture height disregarded. No identity conflict. Largest discrepancy: Roof reads low-hip in render vs nomination flat roofs; flatten/parapet it and make divided double-stair (not single flight) legible. Full review in JUDGE.md.
