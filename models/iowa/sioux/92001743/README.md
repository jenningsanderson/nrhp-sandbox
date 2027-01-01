---
nrhp_ref: '92001743'
name: Fleshman, Charles M. and Emma M. Fischer, House
state: iowa
county: Sioux
city: Hawarden
address: 919 9th St.
gers_id: 27c2e789-dba4-482e-90ee-532ea6902e72
status: finished
held_reason: null
footprint_problem: "CHECKED: point-in-footprint accepted; outline depth 9.6m vs nomination 12.2m, porches/kitchen wing fall outside ML outline (modelled, E porch compressed), anchor unverified. Identity not in doubt."
lon: -96.48121907
lat: 42.99581597
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001743
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 4.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: "CHECKED: point-in-footprint accepted; outline depth 9.6m vs nomination 12.2m, porches/kitchen wing fall outside ML outline (modelled, E porch compressed), anchor unverified. Identity not in doubt."
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.48121907
  lat: 42.99581597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000de3422bdcd1e58c02eb4ce53787f454061ce22cacd1e58c023128596757f4540152642d9ca1e58c035215278757f4540c82cd6cbca1e58c0ab03c534787f4540de3422bdcd1e58c02eb4ce53787f4540
  bbox: [-96.4813104, 42.9957724, -96.4811277, 42.9958596]
publishable: true
---

# 92001743 - Fleshman, Charles M. and Emma M. Fischer, House

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final script = stage 3).
Rounds `rounds/stage-1.gltf` massing, `stage-2.gltf` openings/features,
`stage-3.gltf` materials/refinement. `render.png` via `pipeline/render_gltf_png.py`.
Nomination Text/Photos cache-first from hidden_files/iowa-2026-12-31/nps-cache/;
Mapillary not used. Index/county README untouched (coordinator's). Status: **finished** (independent judge 2026-12-31, mean 3.50, PASS; see JUDGE.md).

## Evidence
Sec.7: 1889 1.5-story cross-gabled upright-and-wing 45x40 ft, S front bay/front gables, W balustrade porch, weatherboard, Italianate bay brackets; E Queen Anne porch, N kitchen wing, brick chimneys. Photo 1 confirms.

## Match decision
Point-in-footprint 27c2e789 accepted. **footprintProblem: outline depth 9.6 m vs nomination 12.2 m; porches/kitchen wing fall outside ML outline (modelled, E porch compressed) — anchor unverified.**

## Stages
1. Massing/footprint lock. 2. Openings/identity features. 3. Materials/refinement (candidate).

## Gaps
Porch extents beyond outline estimated from text/photo; spindlework simplified to rails/columns.

## Independent judge (2026-12-31, did not sculpt)
Mean 3.50 — massing 3.5, openings 3.5, features 4.0, materials 3.5, footprint 3.0; verdict PASS. footprint_problem checked: CHECKED: point-in-footprint accepted; outline depth 9.6m vs nomination 12.2m, porches/kitchen wing fall outside ML outline (modelled, E porch compressed), anchor unverified. Identity not in doubt. Largest discrepancy: Footprint depth shortfall compresses E Queen Anne porch and pushes porches/kitchen wing outside outline; verify porch extents if footprint improves. Full review in JUDGE.md.
