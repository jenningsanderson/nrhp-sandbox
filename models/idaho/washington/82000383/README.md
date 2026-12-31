---
nrhp_ref: '82000383'
name: Weiser Post Office
state: idaho
county: washington
city: Weiser
address: Main and W. 1st Sts.
gers_id: 65ed74f8-c8c0-4597-96b1-7b839e1a2e79
overture_version: 1
status: finished
held_reason: null
lon: -116.971420633
lat: 44.247042867
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000383
sculpt: sculpt.py
anchor:
  lon: -116.971420633
  lat: 44.247042867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a2bcea5c2c3e5dc0a8d205aba01f46406c5ed5592d3e5dc0548cf337a11f46403c1f54982d3e5dc01fc1e84da01f464000a5468d2e3e5dc0787c7bd7a01f4640d0903bb62f3e5dc0e558839c9c1f4640739d465a2a3e5dc09a999999991f4640d9ad0a79293e5dc0f1be85d09c1f464068f228f0293e5dc0749da1139d1f46407472d06f293e5dc05bb1bfec9e1f4640f03158712a3e5dc031ea5a7b9f1f46408550eff3293e5dc01f03684aa11f4640ded737e62b3e5dc08fb81160a21f4640a2bcea5c2c3e5dc0a8d205aba01f4640
  bbox:
  - -116.9716621
  - 44.246875
  - -116.9712791
  - 44.2471428
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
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

# 82000383 — Weiser Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Georgian Revival post office, two-story rectangular main section with one-story ell rear center, red brick with smoothly dressed stone trim/quoins, flat roof parapet perforated with enclosed balustrade ranges (five balusters aligned with central windows), round-arched centered entrance, seven-bay front with middle five slightly outset, two-bay sides, ashlar foundation band, stone band under second-story windows, stone frieze/denticulated cornice, stone coping, coffered first-floor lintels, flat-arched second-floor heads with keystones, 12/12 sash below 8/8 above. Photos from southwest and entrance detail.

## Match decision

Chosen candidate 0 score 53.1 (>=34) dist 1.4m area 550m2 name 'US Post Office Weiser Idaho', margin 37. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.971420633, 44.247042867), never the NRHP point
(-116.97131619099997, 44.24687608800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -22°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 8.2 m / total 9.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.58, 0.27, 0.2, 1], roof [0.36, 0.34, 0.32, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Balustrade ranges simplified to rail segments; eagle medallion/lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 3.5, footprintProblem none (merged recorded as too-big where applicable; cap stands, quality improved only). Middle five front bays moved onto the outset facade plane so seven-bay front reads, enlarged sash, perforated parapet balustrade all round with coping, stacked quoins, dentil cornice, ashlar foundation, two-bay sides both floors, rear ell openings. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/2/2.5/3.5/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Seven-bay front does not read: middle bays are buried/inset behind the facade plane so only the arched entry and end windows show, and the perforated parapet balustrade, quoins and denticulated cornice are token trim; rear ell steps dominate.
footprintProblem: none

Final scores: 3.5/4/3.5/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Seven-bay front, arched entry, quoins and perforated parapet now read with no stage-3 regression; rear ell remains plain.
footprintProblem: none
