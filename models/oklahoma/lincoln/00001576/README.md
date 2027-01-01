---
nrhp_ref: '00001576'
name: Mensch, William Alfred, Building
state: oklahoma
county: lincoln
city: Stroud
address: 218 W. Main St.
gers_id: 58e843a8-ab1d-42cc-9e69-c7433fc49f97
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: merged block footprint;
  model is the documented 25x140ft strip x0..8.1 within it, identity_held merged'
lon: -96.65602215
lat: 35.74877648
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001576
sculpt: sculpt.py
anchor:
  lon: -96.65602215
  lat: 35.74877648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000d28a6f28fc2958c0833fb26fdddf41403ca583f5ff2958c06b2bf697dddf4140ca767412002a58c086432564d6df4140008a366c002a58c06f015768d6df41407702507b002a58c0e29a96b3d2df414066f9ba0cff2958c06b227da4d2df4140834078fefe2958c086151340d6df4140615c6045fc2958c02de4b622d6df414055528259fc2958c0bf26101bd1df41409d1e25c0fa2958c01e2f490ad1df41405025b9b2fa2958c0828c2551d4df41406396e24ff92958c09fd3e242d4df41400f817e3af92958c002e3cfa6d9df4140648511b1f72958c061eb0896d9df4140ec0cf8a1f72958c0f484ca64dddf4140f73878cbfa2958c035745886dddf4140cdb9cac9fa2958c08e01d9ebdddf4140deab5626fc2958c071ba1bfadddf4140d28a6f28fc2958c0833fb26fdddf4140
  bbox:
  - -96.6562794
  - 35.7485669
  - -96.6557393
  - 35.7489617
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: merged
    block footprint; model is the documented 25x140ft strip x0..8.1 within it, identity_held
    merged'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001576 — Mensch, William Alfred, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1922/24 one-story Commercial, 25x140ft, symmetrical limestone north facade, wide display windows, central entry, clerestory strip, wood awning, sandstone side/rear walls, flat roofs rear section 2ft lower (photo: Stroud Conference Center).

## Match decision

Chosen GERS `58e843a8-ab1d-42cc-9e69-c7433fc49f97` v2. merged block footprint; model is the documented 25x140ft strip x0..8.1 within it, identity_held merged. Overture height 4.6090474128723145.
Anchor = footprint ring vertex-mean (-96.65602215, 35.74877648), never the NRHP point
(-96.65597732899994, 35.74876074200006).
Frame u at 0.0deg, model rect u 0.0..8.1 v -23.0..20.3, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 4.6 m / total 5.1 m.
2. Openings/features: 3 front bays, 6 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.72, 0.64, 0.52, 1] ROOF [0.45, 0.43, 0.4, 1] ACCENT [0.2, 0.28, 0.32, 1] texture ashlar.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: merged block footprint; model is the documented 25x140ft strip x0..8.1 within it, identity_held merged") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 00001576 Mensch, William Alfred, Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: merged block footprint; model is the documented 25x140ft strip x0..8.1 within it, identity_held merged
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1922/24 one-story Commercial, 25x140ft, symmetrical limestone north facade, wide display windows, central entry, clerestory strip, wood awning, sandstone side/rear walls, flat roofs rear section 2ft lower (photo: Stroud Conference Center). Model: 1. Massing: footprint-rooted block, flat roof, eave 4.6 m / total 5.1 m. 2. Openings/features: 3 front bays, 6 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.72, 0.64, 0.52, 1] ROOF [0.45, 0.43, 0.4, 1 Match: Chosen GERS `58e843a8-ab1d-42cc-9e69-c7433fc49f97` v2. merged block footprint; model is the documented 25x140ft strip x0..8.1 within it, identity_held merged. Overture height 4.6090474128723145. Anchor = footprint ring vertex-mean (-96.65602215, 35.74877648), never the NRHP point (-96.65597732899994 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: merged block footprint; model is the documented 25x140ft strip x0..8.1 within it, identity_held merged
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band and awning brackets; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
