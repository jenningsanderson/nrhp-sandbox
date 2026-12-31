---
nrhp_ref: '87002223'
name: Chief Theater
state: new-mexico
county: mckinley
city: Gallup
address: 228 W. Coal Ave.
gers_id: ab9fc577-7521-4915-ba38-2b50b55c5ef7
overture_version: 2
status: finished
held_reason: null
lon: -108.7439159
lat: 35.52708172
eave_height_m: 10.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002223
sculpt: sculpt.py
anchor:
  lon: -108.7439159
  lat: 35.52708172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c8597d1a9c2f5bc0d8101c9771c3414052746e249a2f5bc04ef9c6c672c34140d4c21b889b2f5bc0c830ddda78c34140d4916d2a9c2f5bc0380e61a17bc341404a777c209e2f5bc0c125b6717ac34140209caad69d2f5bc081c6962f79c34140c8597d1a9c2f5bc0d8101c9771c34140
  bbox:
  - -108.7440263
  - 35.526904
  - -108.7437831
  - 35.5272104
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
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002223 — Chief Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1936 Pueblo Deco facade, stucco, stepped setbacks vertical emphasis, zigzag string courses coral/blue, four bays vertical metal strips, marquee across facade, recessed double-door/show windows. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `ab9fc577-7521-4915-ba38-2b50b55c5ef7` v2, score 41.5, dist 23.5 m,
area 375.9 m², sources OpenStreetMap, Overture name 'Chief Theater'.
score 41.5 named 'Chief Theater' 23.5m; nearest unnamed 497m2 at 8.1m rejected (overlapping Grand-area duplicate), name+size convergence.
Anchor = footprint ring vertex-mean (-108.7439159, 35.52708172), never the NRHP point
(-108.74417121399995, 35.526927070000056).
Footprint problem: NRHP point offset toward neighbouring building.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.9×30 m main block on footprint axes
   (u at -160°, front at +v, centre offset -0.8,0.2), roof flat, plus documented wings/towers where present.
2. Openings/features: 4 front bays, 5 side bays, 2 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 10.0 m / total 12.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: coral confined to thin zigzag/strips/marquee letters (windows/marquee dark/trim), stepped setback masses + stepped parapet, marquee within facade, party sides blank. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.
