---
nrhp_ref: 86001454
name: "First National Bank of Haxtun"
state: colorado
county: phillips
city: "Haxtun"
address: "145 S. Colorado Ave."
gers_id: a6f50944-ed25-428e-a155-950ad1437764
overture_version: 1
status: held
held_reason: "awaiting independent judge; shared/merged block footprint 2528m2 with 02000263; modelled bank portion offset south"
lon: -102.62898009444444
lat: 40.64184558888889
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001454
sculpt: sculpt.py
anchor:
  lon: -102.62898009444444
  lat: 40.64184558888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000a4a99ecc3fa859c00af0822d1b5244402e0fe37f3ca859c0f8b2a3271b5244404035b9733ca859c0e4897b87365244405b33e83a43a859c008043a9336524440ba522a3c43a859c0df484508345244400986185440a859c062cb3c033452444068a55a5540a859c0282f8dba3152444027e4de5740a859c0c00644882b524440f6cc374742a859c013059f8b2b52444055ec794842a859c0a9e4524b29524440b3ff4b6345a859c0bb21325129524440a7de646545a859c08eaf3db3245244400db045c142a859c0113235ae24524440a26f1cc242a859c0e39f6351225244409269238d40a859c0fae1314d22524440f188658e40a859c00d11dced1f524440b0ca85ca3fa859c0795105ed1f524440a4a99ecc3fa859c00af0822d1b524440
  bbox: [-102.6292356, 40.6414537, -102.6286897, 40.6422905]
publishable: false
footprint_problem: "shared/merged block footprint 2528m2 with 02000263; modelled bank portion offset south"
---

# 86001454 — First National Bank of Haxtun

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; shared/merged block footprint 2528m2 with 02000263; modelled bank portion offset south. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1917 1-story red brick Neo-Classical bank white marble trim, flat roof parapet marble coping denticulated entablature, paired marble pilasters central bay, tripartite windows transoms, pedimented entrance. Photo1 viewed. Shared merged block with Shirley Hotel.

## Match decision

Chosen GERS `a6f50944-ed25-428e-a155-950ad1437764` v1, candidate #0, score 90.0, dist 0.0 m,
area 2527.5 m², name None, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: shared/merged block footprint 2528m2 with 02000263; modelled bank portion offset south.
Anchor = footprint ring vertex-mean (-102.62898009444444, 40.64184558888889), never the NRHP point [-102.62870051899995, 40.64162893400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×14 m block on footprint axes (u at 93.3°,
   front at +v), flat roof, eave 5.6 m / total 6.4 m.
2. Openings/features: 3 front bays, 1 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.28, 0.21, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick/marble. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.
