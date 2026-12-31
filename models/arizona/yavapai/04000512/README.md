---
nrhp_ref: '04000512'
name: Mountain States Telephone and Telegraph Exchange Building
state: arizona
county: yavapai
city: Prescott
address: 116 N. Marina St.
gers_id: 38b88168-4b82-4c6d-9869-08f46ab00183
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46832184
lat: 34.54443983
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000512
sculpt: sculpt.py
anchor:
  lon: -112.46832184
  lat: 34.54443983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006d7d4743fc1d5cc05af67f69ac4541406d945055fc1d5cc0a89086ae9f4541403c889d29f41d5cc00238ac5f9f45414083dbdac2f31d5cc09c5e189fb845414022991fc9f61d5cc078126cb7b8454140b13cfec1f61d5cc04712ceb8ba4541400e19ea0bfc1d5cc0ee3c96e3ba454140f6ed2422fc1d5cc09358ada7b1454140c23f5bbdf91d5cc0c9e13895b14541406e6f12def91d5cc049b9a063ac4541406d7d4743fc1d5cc05af67f69ac454140
  bbox:
  - -112.4685262
  - 34.5439262
  - -112.468003
  - 34.5447659
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000512 — Mountain States Telephone and Telegraph Exchange Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: merged block footprint; documented-size block modelled within it, awaiting re-judge. No judge scores claimed.

## Evidence

1933 polychrome Art Deco exchange, 38x51ft one story over walk-out basement, poured concrete, sand terra-cotta tile + white stucco, parapet with terra-cotta coping and chevron frieze, raised corner pavilion with angle finials, east entrance, paired tall windows with decorative grilles/transoms. Photos east+west elevations viewed.

## Match decision

Chosen GERS `38b88168-4b82-4c6d-9869-08f46ab00183` v2, score 24.1, dist 15.9 m,
area 3898.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 3898m2 is a merged downtown block, not the 180m2 building; modelled documented 11.6x15.5m block at Marina St (east) portion of merged footprint, identity_held merged. No defensible standalone footprint.
Anchor = footprint ring vertex-mean (-112.46832184, 34.54443983), never the NRHP point [-112.46867055599995, 34.543855585000074].

## Model / stages / palette / heights

1. Massing: modelled 11.6×15.5 m block on footprint axes (u at 90°, front at +v, centre offset -8,-18 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.82, 0.72, 0.58, 1], roof [0.45, 0.42, 0.4, 1], accent [0.2, 0.28, 0.3, 1], texture stucco — from evidence, not generic tan.

Heights eave 4.6 m / total 5.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): paired tall Deco windows with grille bars on front and side modelled walls, stepped chevron frieze, terra-cotta coping band, stepped angle finials at full weight, entrance-pavilion lintel. Merged downtown-block footprint identity unchanged/held; documented 38x51 ft block modelled within it.

## Judge reviews

# Judge — 04000512 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 3.5/2.5/2.5/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: merged downtown-block footprint (3898.8m2) for 38x51ft building; Art Deco paired windows, grilles and chevron frieze barely legible
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Flat parapet block and sand/white palette approximate east elevation; corner finials are tiny cubes at wrong visual weight, entrance pavilion and terra-cotta coping/chevron detail are lost, openings sparse and irregular in render.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: merged 3898.8m2 downtown-block footprint for 38x51ft building; flat parapet roof reads as pyramid and paired Deco windows remain sparse in render
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Chevron frieze/coping/finials/grille bars added vs stage-3 and are directionally correct, but finials read as dark blocks and openings lack paired rhythm at render scale. No signage invented.
