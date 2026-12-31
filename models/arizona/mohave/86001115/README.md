---
nrhp_ref: '86001115'
name: Blakeley, William G., House
state: arizona
county: mohave
city: Kingman
address: 503 Spring St.
gers_id: b2a55be8-13d8-4cea-a76a-cdf77957d0c9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0507792
lat: 35.19179024
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001115
sculpt: sculpt.py
anchor:
  lon: -114.0507792
  lat: 35.19179024
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c7c49c5640835cc0e1849dbd8e9841402c17e07140835cc07cd9d1938d984140a94c310741835cc011c7bab88d984140204f818241835cc03da0c78388984140c238132e3f835cc07fa9faf087984140697d80a43e835cc00bc2cbc28d984140f706ba513f835cc01d2dbdec8d984140746db9443f835cc05ea6817a8e984140c7c49c5640835cc0e1849dbd8e984140
  bbox:
  - -114.0508734
  - 35.1916486
  - -114.0506984
  - 35.1918561
publishable: false
footprint_problem: merged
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

# 86001115 — Blakeley, William G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1887 Neo-Colonial Revival adobe house, thick stucco, 45x40ft, hip asphalt-shingle roof eyebrow vent east slope, boxed eaves, 2/2 paired+discrete wood windows, central entry classical pediment on columns single door, central pediment ornament, rear addition (front veranda removed 1920s). Form+photo read/viewed.

## Match decision

Chosen GERS `b2a55be8-13d8-4cea-a76a-cdf77957d0c9` v2, score 33.6, dist 6.4 m,
area 264.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest 264.1m2 dist6.4m score33.6 (just below 34) assumptive <=25m, identity_held; rear addition explains area vs 45x40ft. Margin 12.3.
Anchor = footprint ring vertex-mean (-114.05077920, 35.19179024), never the NRHP point
(-114.05078217499994, 35.19159623000007). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.8×13.1 m block on footprint axes (u at 81.4°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): 45x40ft near-square core delineated from the lower rear addition (seam, separate roof, boxed eaves on core only), paired 2/2 on core front, eyebrow vent, entry columns enlarged. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 4.2 m / total 6.6 m from form stories + photo proportion.
Palette wall [0.82, 0.78, 0.7, 1] / roof [0.45, 0.42, 0.4, 1] / accent [0.35, 0.3, 0.26, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001115 Blakeley, William G., House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: elongated 21.8x13.1 m footprint contradicts near-square 45x40 ft house
footprintProblem: merged

## Critique
Hip roof, boxed eaves, central pediment entry on columns and pediment ornament are attempted, but rear addition stretches the plan and eyebrow vent/paired 2/2 rhythm are weak. Thick stucco adobe palette plausible. Footprint likely merged house+addition.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: elongated merged footprint still contradicts the near-square 45x40 ft house; rear addition reads as a roof tray
footprintProblem: merged

### Critique
Near-square core delineated from the lower rear addition by seam/separate roof/boxed eaves on the core only, paired 2/2 windows, eyebrow vent and enlarged entry columns all help, but the whole modelled volume remains elongated and the addition roof/eyebrow box are crude. Thick stucco adobe palette is plausible.

### Regression / detail check
Vs stage-3: core/addition separation is evidence-based; eyebrow vent as a box is a detail regression. Windows regular; hip roof/pediment entry silhouette retained.
