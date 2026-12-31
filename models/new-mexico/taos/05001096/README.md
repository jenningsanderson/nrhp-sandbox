---
nrhp_ref: 05001096
name: Couse, Eanger Irving, House and Studio--Sharp, Joseph Henry, Studios
state: new-mexico
county: taos
city: Taos
address: 146 Kit Carson Rd.
gers_id: 2a5a1cac-87ac-4d75-a77f-aa531f328bd7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.57199126
lat: 36.40792207
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001096
sculpt: sculpt.py
anchor:
  lon: -105.57199126
  lat: 36.40792207
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000df4d5c339e645ac06caf05bd3734424043b40c279f645ac002ebddc435344240a47d62539d645ac09221c7d633344240826ed4af99645ac02f0ca2ff2f3442408f9b2b9496645ac05439ed2939344240e68931fa9b645ac0f8510dfb3d3442400f79701c9d645ac01ef2e0383a3442408e05854199645ac0c6ccf4013734424016e6f3409a645ac0805ab16433344240df4d5c339e645ac06caf05bd37344240
  bbox:
  - -105.5722139
  - 36.4077148
  - -105.5716906
  - 36.4081415
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001096 — Couse, Eanger Irving, House and Studio--Sharp, Joseph Henry, Studios

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

T-shaped single-story adobe Couse House/Studio (c.1835 chapel core, additions) with Sharp studios; flat rubber roofs, shaped Mission/Pueblo Revival parapets N/S/E, sloping 1909 studio roof rising above roofline at south tip, stucco walls, stone/concrete foundations in later sections, 6/6 sash with shutters in east wing, 6ft open porches with chamfered posts, arched gateway to Kit Carson Rd (1913). Main house c.108x141ft. Photos 1-3 viewed (north gateway, south/east elevations, stone circle).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `2a5a1cac-87ac-4d75-a77f-aa531f328bd7` v1, score 37.2, dist 2.8 m,
area 885.8 m², name None, evidence ['dist 2.8m'].
Top candidate score37.2 dist2.8m area885.8m2; footprint is a merged Couse+Sharp complex outline (bbox c.47x47m vs documented 33x43m main house) - identity convergent by address 146 Kit Carson Rd and proximity, but Sharp studio volumes are not separable in this footprint.
Anchor = footprint ring vertex-mean (-105.57199126, 36.40792207), never the NRHP point
(-105.57215759599995, 36.40797858700006).
Footprint problem: merged complex footprint; Sharp studios not distinct.

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.10×38.95 m plan on footprint axes
   (u at -22.2°, front at +v), flat roof, eave 3.6 m / total 5.4 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 3.6 m / total 5.4 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

T-plan carved as north/east(Sharp)/south wings around courtyard notch inside footprint shell; sloping 1909 studio shed roof; arched gateway + 6/6 east windows on actual footprint edges; porch attached to north wing courtyard face. Remaining: Sharp volumes still approximate within merged outline; shutters not modelled.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Merged shell demoted to a low outline wall; north/east/south wings distinct with parapet strips instead of roof slabs, light courtyard floor in the T notch, porch and doors/windows proud on the actual wing faces, 6/6 east windows with shutters, arched gateway in a raised wall segment on the north footprint edge, shaped parapet humps north and east; stucco texture on a light base with explicit baseColorFactor. The Sharp-studio wing placement/split inside the merged outline is inferred, not documented fact. Remaining: merged footprint; shutter/studio detail simplified.
