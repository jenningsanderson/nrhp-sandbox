---
nrhp_ref: '75000365'
name: Prescott Public Library
state: arizona
county: yavapai
city: Prescott
address: 125 E. Gurley St.
gers_id: 48030527-bab3-46da-a1e4-e6f7a2aa30d9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46836607
lat: 34.54124824
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000365
sculpt: sculpt.py
anchor:
  lon: -112.46836607
  lat: 34.54124824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000f62fa41efd1d5cc0b060d1634a454140ae80423dfd1d5cc05c81d71d41454140dc4eb6dcf41d5cc09de62ed340454140ee5d83bef41d5cc01c45d61a4a454140032fe9def91d5cc081ae22484a454140271cd544fa1d5cc0d4ac7d4b4a4541407f30f0dcfb1d5cc08de612584a454140f62fa41efd1d5cc0b060d1634a454140
  bbox:
  - -112.4685815
  - 34.5410408
  - -112.468063
  - 34.5413327
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000365 — Prescott Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: merged footprint; library block modelled at west portion, awaiting re-judge. No judge scores claimed.

## Evidence

Prescott Public Library (Carnegie): rectangular masonry/red-brick building, rusticated stone base, giant pilasters, entablature/cornice, flat roof behind parapet, north entrance with pedimented portico steps and large arched window above, PUBLIC LIBRARY frieze, tall regular windows, east double doors with carved stone pediment. Photos north+corner viewed.

## Match decision

Chosen GERS `48030527-bab3-46da-a1e4-e6f7a2aa30d9` v1, score 37.9, dist 2.1 m,
area 1467.8 m², sources ['OpenStreetMap']. Nearest 1467.8m2 footprint is merged with adjacent buildings east; modelled library block at west portion within merged footprint, identity_held merged. Rejected 215.9m2 sliver east as partial/neighbour.
Anchor = footprint ring vertex-mean (-112.46836607, 34.54124824), never the NRHP point [-112.46807594699999, 34.541022303000034].

## Model / stages / palette / heights

1. Massing: modelled 19×27 m block on footprint axes (u at 0°, front at +v, centre offset -13,-4 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.72, 0.62, 0.5, 1], roof [0.42, 0.4, 0.38, 1], accent [0.22, 0.24, 0.26, 1], texture stone — from evidence, not generic tan.

Heights eave 8.6 m / total 9.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): pedimented entry hood with portico columns flanking an enlarged arched window, PUBLIC LIBRARY frieze inscription panel (lettering not modelled), giant front/side pilasters, entablature, rustication grooves, tall regular windows all elevations, east double doors with pediment slab. Merged footprint identity unchanged/held.

## Judge reviews

# Judge — 75000365 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: merged 1467.8m2 footprint; pedimented portico, large arched window, pilasters, entablature and PUBLIC LIBRARY frieze missing
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Flat-roof parapet masonry block is the right type but reads as blank warehouse: rusticated base becomes dark band, tall regular windows and east pedimented doors absent, signage/frieze not modelled. Library identity not legible.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3/3/2.5/2 = 2.70
Verdict: HELD
Largest discrepancy: merged 1467.8m2 footprint; pedimented portico/large arched window/PUBLIC LIBRARY frieze not legible and red-brick building given tan stone palette
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Pilasters, entablature, rustication and tall windows added vs stage-3, but dark base is over-heavy, roof reads hipped vs flat parapet, and window triangles are painter artefacts not scored. Lettering correctly not modelled.
