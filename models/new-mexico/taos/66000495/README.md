---
nrhp_ref: '66000495'
name: Blumenschein, Ernest L., House
state: new-mexico
county: taos
city: Taos
address: Ledoux St.
gers_id: d4003556-ed1a-4124-bd85-90cfef53ceb2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.57644939
lat: 36.40581771
eave_height_m: 3.4
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000495
sculpt: sculpt.py
anchor:
  lon: -105.57644939
  lat: 36.40581771
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000f5db323be6645ac0b0d705cdf83342408fb1c9d0e7645ac0819b2045f8334240e353008ce7645ac0e9ee3a1bf2334240c5967906e8645ac0550152f6f13342400c46dbe7e7645ac07a731310ee3342409c621faee6645ac0a420d335ee334240964627a6e6645ac08cc45feeee334240514aad9ce2645ac03231a715f0334240d4b59b85e2645ac0c20b6cdfed33424016c50666e0645ac0ebe63d29ee334240876643a3e0645ac0c6747c0ff2334240451559c6e1645ac0784dfeddf1334240c2a96adde1645ac04ef62a8df33342406872d64ce3645ac06ce1c336f3334240a42e6354e3645ac0cb03a271f2334240a98cda58e4645ac0a228d027f23342406dd04d51e4645ac0ad1809c8f2334240558847e2e5645ac0ef7d607df2334240f5db323be6645ac0b0d705cdf8334240
  bbox:
  - -105.5766617
  - 36.4056968
  - -105.5761962
  - 36.4060303
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000495 — Blumenschein, Ernest L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

11-room single-story Spanish Colonial adobe (pre-1823), cement-stucco over adobe, flat roof, enclosed by mud walls with gateway into interior courtyard on Ledoux St; T-shaped lot c.125ft on Ledoux. Photos viewed: gateway/portal frame and courtyard wall from Ledoux, house behind wall.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `d4003556-ed1a-4124-bd85-90cfef53ceb2` v2, score 74.0, dist 4.2 m,
area 713.6 m², name Ernest L Blumenschein House Historic Site, evidence ['dist 4.2m', "name-sim 0.53 'Ernest L Blumenschein House Historic Site'", 'road-name in building name'].
Top candidate score74.0 dist4.2m, name 'Ernest L Blumenschein House Historic Site' - name+distance convergence; area713.6m2 is courtyard complex incl. walls/outbuildings, larger than house alone.
Anchor = footprint ring vertex-mean (-105.57644939, 36.40581771), never the NRHP point
(-105.57670314499995, 36.40581097100005).
Footprint problem: courtyard complex merged into one footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.43×37.34 m plan on footprint axes
   (u at -16.1°, front at +v), flat roof, eave 3.4 m / total 3.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.4 m / total 3.9 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Enclosed courtyard carved between west/south/east wings inside mud-wall footprint shell; gateway arch+posts+lintel on its actual edge; courtyard portal attached to south wing; exterior windows on footprint edges. Remaining: wing split inferred from merged outline.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Mud-wall shell lowered below the house eaves so the house-behind-wall relationship reads; gateway arch enlarged in a raised wall segment on its footprint edge with posts and lintel beam; light courtyard floor, thicker courtyard portal, doors/windows proud on wing faces (courtyard and exterior); stucco with explicit baseColorFactor. Wing splits inside the merged courtyard-complex outline are inferred placement, not documented fact. Remaining: merged footprint.
