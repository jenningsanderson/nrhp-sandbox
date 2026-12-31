---
nrhp_ref: '85001872'
name: Three Mediterranean Cottages on Pajarito Street
state: arizona
county: santa_cruz
city: Nogales
address: 102--104 Pajarito
gers_id: 011d7e7e-c07b-4b21-821c-01420f2e3827
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93626807
lat: 31.3417844
eave_height_m: 3.5
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001872.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001872.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001872
sculpt: sculpt.py
anchor:
  lon: -110.93626807
  lat: 31.3417844
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ff74a84bebbb5bc05223997a82573f4016b4da0decbb5bc05df92ccf83573f40c225112bedbb5bc01aadfe637c573f40d57f31b6ebbb5bc09ef3aed579573f40c35cf7fbeabb5bc0e90885ad7e573f4099c3a4aeebbb5bc059ec40e77f573f40ff74a84bebbb5bc05223997a82573f40
  bbox:
  - -110.9363506
  - 31.3417028
  - -110.9362173
  - 31.341855
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001872 — Three Mediterranean Cottages on Pajarito Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
1927 Three Mediterranean Cottages, adobe stucco, flat/shed Mexican clay tile, parapets/tile coping, 1/1+2/2 windows, parapeted entry porch, round-arched window hoods, glazed tile inlay, each cottage 30x25ft, site 3 cottages+garage; photo white cottages tile roofs arched porch. Modelled matched cottage only. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `011d7e7e-c07b-4b21-821c-01420f2e3827` v1, score 90.0, dist 0.0 m, area 111.4 m², margin 51.4, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-110.93626807, 31.34178440), never NRHP point [-110.93630633999999, 31.341813536000075]. Held/identity: awaiting judge; complex of 3, modelled point-in-footprint cottage only, other cottages not modelled.

## Model / stages / palette / heights
1. Massing: modelled block 11×8.5 m on footprint axes (u 62.7°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): All three cottages modelled (centre on footprint, flankers documented 30x25ft with inferred spacing flagged, garage omitted as position unevidenced); parapeted flat roof with tile coping and low inset shed tile replaces dominant red shed; arched hoods, tile inlay medallion, parapeted porch arch added.
Heights eave 3.5 m / total 4.3 m from form/photo proportion (inference where form silent). Palette wall [0.9, 0.85, 0.76, 1] roof [0.62, 0.34, 0.24, 1] accent [0.3, 0.26, 0.22, 1], texture adobe. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001872 (independent, az2-1 Santa Cruz)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: only one of the three documented cottages is modelled, and its full red shed tile roof dominates over the parapeted flat/shed form in the photo
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Single stucco cottage with arched windows, entry porch on columns and tile palette is recognisable, and the point is in the footprint. The complex of three cottages plus garage is incomplete, round-arched hoods/glazed tile inlay are absent, and footprint area exceeds one documented 30x25 ft cottage.

Regression/detail check: Chimney matches photo in kind; no invented tower; porch is simple, not over-complicated.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: flanking cottages are placed at inferred spacing outside the single matched footprint and the garage is omitted
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: All three cottages now modelled with parapeted flat roofs/tile coping, arched hoods, tile inlay and porch arch, replacing the dominant red shed. Centre cottage is point-in-footprint; flanker positions are inference and roofs render dark/flat.

Regression/detail check: Vs stage-3: complex completed in count but spacing is new inference, flagged; no garage invented, openings regular.
