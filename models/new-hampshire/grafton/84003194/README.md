---
nrhp_ref: 84003194
name: Hutchins, Jeremiah, Tavern
state: new-hampshire
county: grafton
city: Bath
address: NE of Bath on US 302
gers_id: 4138c00d-aa54-4526-94d5-12b27aee660d
overture_version: 4
status: finished
held_reason: null
lon: -71.94367245
lat: 44.178169233333335
eave_height_m: 6.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003194
sculpt: sculpt.py
anchor:
  lon: -71.94367245
  lat: 44.178169233333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a3b899c063fc51c0e65c8aabca164640c233a14962fc51c0785270c2ce1646406d437bab64fc51c018721184d0164640c643296b65fc51c0963d096cce164640fbdd85f766fc51c0e9abf58fcf164640b90265ae67fc51c0d8ea1791cd164640a3b899c063fc51c0e65c8aabca164640
  bbox:
  - -71.9438282
  - 44.17806
  - -71.943499
  - 44.1782384
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003194 — Hutchins, Jeremiah, Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Large two-story square white clapboard tavern, kitchen ell west flush south, hip roofs black asphalt, five-bay east front recessed central six-panel door sidelights/transom, 6/6 sash, eight-bay south (five main central entrance + three ell), two tall chimneys longitudinal walls, third kitchen chimney, rear oriel and small hip dormer. Photo 1 viewed.

## Match decision

Chosen 4138c00d v4 score37.3 dist2.7m area268.7. Rejected top 2aedd8aa 99.1m2 dist1.7m - too small for 48x40ft main+ell, likely secondary building.
Identity: confident by size/form: main 48x40ft + ell 22x26ft =231m2 vs 269m2 footprint; small neighbour rejected.
Anchor = footprint ring vertex-mean (-71.94367245, 44.178169233333335), never the NRHP point [-71.94384096199997, 44.178126004000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 65.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 6.3 m / total 8.8 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 84003194 Hutchins, Jeremiah, Tavern
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: South elevation has six windows plus door versus documented eight bays; add missing ell/main bays.
footprintProblem: none
Square two-story tavern, kitchen ell and hip roofs match photo/plan.
Five-bay east front with recessed center door is correct; south bay count is short.
Two longitudinal chimneys plus kitchen chimney, rear oriel and hip dormer are present.
Size/form convergence is convincing after rejecting the small neighbour.
