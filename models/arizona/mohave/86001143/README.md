---
nrhp_ref: '86001143'
name: House at 105 Spring St.
state: arizona
county: mohave
city: Kingman
address: 105 Spring St.
gers_id: dde46680-eba5-4985-b25b-bd6e6b152a1b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05760571
lat: 35.19235784
eave_height_m: 4.1
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001143
sculpt: sculpt.py
anchor:
  lon: -114.05760571
  lat: 35.19235784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e199d024b1835cc06d6468869e9841407ceb68c1b0835cc0622c78769e9841404046e5cbb0835cc0dfc325c79d9841402fca2203af835cc0b5e8537d9d984140a10f3bf8ae835cc0cd107d2d9e9841409b801596ae835cc0c1d88c1d9e9841406ba05456ae835cc0e3885a3fa2984140b1b90fe5b0835cc08f1436a8a2984140e199d024b1835cc06d6468869e984140
  bbox:
  - -114.057687
  - 35.1923062
  - -114.0575157
  - 35.1924639
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001143 — House at 105 Spring St.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

c.1911 Bungalow rusticated concrete-block house 30x40ft 1 story, medium gable asphalt shingles open bracketed eaves clapboard gables, single+triplet 4-arch/1-lite double-hung wood original, central single door flanked by single+triplet windows, gable-roof bracketed porch concrete floor stone columns/foundation, rear porch enclosed. Form+photo read/viewed.

## Match decision

Chosen GERS `dde46680-eba5-4985-b25b-bd6e6b152a1b` v2, score 34.9, dist 5.1 m,
area 223.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen 223m2 score34.9 dist5.1m named Historic Cohenour House; area larger than 30x40ft (porch/addition) and 127m2 rival at 22.4m noted, identity_held.
Anchor = footprint ring vertex-mean (-114.05760571, 35.19235784), never the NRHP point
(-114.05772851599994, 35.192306178000024). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×16.3 m block on footprint axes (u at -5.6°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): 30x40ft core modelled at documented size, excess footprint lowered as rear enclosed porch/addition, rusticated coursing, bracketed eaves/porch, triplet+single rhythm on core front. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 4.1 m / total 6.7 m from form stories + photo proportion.
Palette wall [0.66, 0.6, 0.53, 1] / roof [0.46, 0.43, 0.4, 1] / accent [0.34, 0.29, 0.24, 1], texture ashlar, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001143 House at 105 Spring St. (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 223 m2 near-square footprint vs documented 30x40 ft house
footprintProblem: too-big

## Critique
Gable-roof bracketed porch on stone columns, central door flanked by triplet windows and rusticated block palette are correct in idea; open bracketed eaves/clapboard gables generic. Named Cohenour candidate helps, but area rival at 127 m2 and porch/addition inflation keep footprint fit and identity held.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: 223 m2 near-square footprint remains too big for the documented 30x40 ft house
footprintProblem: too-big

### Critique
30x40 ft core at documented size, excess footprint lowered as rear enclosed porch/addition, rusticated coursing, bracketed eaves/porch and triplet+single rhythm on the core front improve openings and delineation. Named Cohenour candidate helps, but the 127 m2 area rival and porch/addition inflation keep footprint fit and identity held.

### Regression / detail check
Vs stage-3: core rhythm regular and documented; rear low volume is plain but evidence-based. Gable/porch/stone-column silhouette retained, no invented detail.
