---
nrhp_ref: '85001871'
name: Noon, A. S., Building
state: arizona
county: santa_cruz
city: Nogales
address: 246 Grande
gers_id: f4dfb810-45ea-47c0-a662-b80a57080b58
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.94053687
lat: 31.33611923
eave_height_m: 7.0
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001871
sculpt: sculpt.py
anchor:
  lon: -110.94053687
  lat: 31.33611923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c365daa2dbc5bc07f70992e1f563f406a52657330bc5bc06b7d361724563f40a9bc1de134bc5bc07c9c69c2f6553f404b896e0734bc5bc0d62f229bf5553f403c365daa2dbc5bc07f70992e1f563f40
  bbox:
  - -110.9407275
  - 31.3357789
  - -110.9402872
  - 31.3364882
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001871 — Noon, A. S., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
1915-16 A.S. Noon Building 2 stories 100x40ft, reinforced-concrete frame brick curtain/stucco, flat parapet, grouped 1/1 windows, six symmetrical storefronts recessed central/corner entries; photo long facade paired upper windows over storefronts. Footprint 80.9x18m/933m2 is merged strip; modelled documented 30.5x12.2m block offset toward NRHP point end, openings on modelled walls only. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `f4dfb810-45ea-47c0-a662-b80a57080b58` v1, score 36.2, dist 3.8 m, area 933.3 m², margin 8.8, sources ['OpenStreetMap'], evidence ['dist 3.8m']. Anchor = footprint ring vertex-mean (-110.94053687, 31.33611923), never NRHP point [-110.94030458299994, 31.336311631000058]. Held/identity: awaiting judge; identity_held merged footprint, score36.2 dist3.8m, modelled subset.

## Model / stages / palette / heights
1. Massing: modelled block 30.5×12.2 m on footprint axes (u -108.6°, front +v, centre offset -22,3), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Upper windows paired/grouped over each of 6 storefronts (and side), distinct recessed arched corner entry added; documented 30.5x12.2m subset within merged strip unchanged, footprint fit still unverifiable from polygon.
Heights eave 7.0 m / total 7.5 m from form/photo proportion (inference where form silent). Palette wall [0.78, 0.7, 0.6, 1] roof [0.45, 0.44, 0.45, 1] accent [0.3, 0.27, 0.24, 1], texture brick. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001871 (independent, az2-1 Santa Cruz)

Scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: documented 30.5x12.2 m block is a subset offset within an 80.9 m merged strip footprint, so footprint fit cannot be verified from the matched polygon
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Six storefront bays with upper windows, central door and parapet/string bands match the long commercial facade; upper windows are single where the photo shows paired/grouped units, and recessed corner entry is not distinct. Identity score 36.2 with merged geometry keeps this held.

Regression/detail check: Storefront rhythm is regular as documented; no invented signage lettering or cornice ornament.

## Re-judge (stage-5, independent)

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: documented 30.5x12.2 m block remains an offset subset of an 80.9 m merged strip footprint, unverifiable from the polygon
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Paired/grouped upper windows over six storefronts and distinct recessed arched corner entry now match photo; parapet/string bands present. Identity score 36.2 with merged geometry caps footprint fit.

Regression/detail check: Vs stage-3: window pairing and corner entry are documented corrections; storefront rhythm regular, no signage lettering.
