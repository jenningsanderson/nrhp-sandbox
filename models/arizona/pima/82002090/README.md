---
nrhp_ref: '82002090'
name: Smith, Professor George E. P., House
state: arizona
county: pima
city: Tucson
address: 1195 E. Speedway
gers_id: 75c1b77f-4776-491c-aaf6-24c6fa075432
overture_version: 4
status: finished
held_reason: null
lon: -110.95405756
lat: 32.23627539
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002090
sculpt: sculpt.py
anchor:
  lon: -110.95405756
  lat: 32.23627539
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000abc934f0fbd5bc0bba3b558401e40400355489e10bd5bc0e522635a401e4040ceb4b39e10bd5bc06fb081be3e1e4040e07e654a10bd5bc0daf0aabd3e1e40403f9ea74b10bd5bc029f686b13b1e4040d43208620fbd5bc09436b0b03b1e4040d43208620fbd5bc0293e3e213b1e4040ed35f39a0dbd5bc000bf901f3b1e40408e16b1990dbd5bc0864e74023f1e404022eaf4720ebd5bc01b0e4b033f1e404022eaf4720ebd5bc0f779e7ab3f1e4040d41bff4f0fbd5bc08c39beac3f1e40400abc934f0fbd5bc0bba3b558401e4040
  bbox:
  - -110.9541394
  - 32.2361793
  - -110.9539551
  - 32.2363389
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002090 — Smith, Professor George E. P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-and-half-story vernacular Queen Anne/Anglo-Territorial, asymmetrical 1-story hip-roofed red-brick main block, volcanic-stone foundation, wide 1/1 sash flat arches keystone motif, brick string courses sill/lintel, asphalt shingles over cedar, 3 chimneys (mid-wall E/W corbelled + east ridgeline), south 3x1-bay veranda western 2/3 with 4 Tuscan piers on brick pedestals, shed roof, center pediment, sleeping-porch balustrade above, broad gambrel wall dormer painted wood shingles with elliptical arch, 3-sided bay west rear. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `75c1b77f-4776-491c-aaf6-24c6fa075432` v4, score 51.8, dist 1.0 m, area 239.3 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Smith House'.
Identity: name-sim 'Smith House' dist1.0m score51.8.
Anchor = footprint ring vertex-mean (-110.95405756, 32.23627539), never the NRHP point [-110.95394486699996, 32.23618878900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.7×16.9 m modelled block (shrink 0.96/0.96 of footprint bbox where merged/oversize), u at 180°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.55, 0.3, 0.22, 1] roof [0.42, 0.38, 0.34, 1] accent [0.08, 0.12, 0.16, 1] (brick); flat roofs pale behind parapets where applicable.

Heights eave 4.4 m / total 7.6 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82002090 Smith, Professor George E. P., House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3.5/3/3.5/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: gambrel wall dormer reads as boxy gabled block; sleeping-porch rail floats slightly above veranda roof
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: 1.5-story vernacular Queen Anne/Anglo-Territorial, asymmetrical 1-story hip-roofed red-brick main block, volcanic-stone foundation, wide 1/1 sash flat arches/keystones, brick string courses, asphalt shingles, 3 chimneys (E/W mid-wall corbelled + east ridgeline), south veranda western 2/3 with 4 Tuscan piers on brick pedestals, shed roof, center pediment, sleeping-porch balustrade, broad gambrel wall dormer with elliptical arch, 3-sided west rear bay. Photos confirm veranda, pediment, gambrel dormer, chimneys.
- Render front+opposite: hip roof, attached veranda with pedestals/piers/pediment, dormer, three chimneys and string-course bands legible; dormer is a wide gabled box not gambrel profile, west rear bay absent, balustrade rail starts just above porch roof (slight float), windows regular dark glass with bowtie shards, none on bbox voids. No unevidenced dormer/signage; chimneys/dormer evidenced.
- Materials: red-brick wall/grey-brown roof/dark glass palette from sculpt.py correct (renderer ignores wall texture); foundation not differentiated. Footprint: named Smith House dist 1.0 m, shrink 0.96, fit 4.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.
