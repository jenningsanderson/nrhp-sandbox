---
nrhp_ref: '100004030'
name: John Gaw Meem Architects Office
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1101 Camino De Cruz Blanca
gers_id: 2838f4f6-e9fb-4291-95e5-41b8f7dfe45f
overture_version: 2
status: finished
held_reason: null
lon: -105.92171720540541
lat: 35.67036525945946
eave_height_m: 3.9
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004030
sculpt: sculpt.py
anchor:
  lon: -105.92171720540541
  lat: 35.67036525945946
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000026000000625ffc7efb7a5ac092f1de07d6d54140c60ac8a8fc7a5ac0f2272a1bd6d5414002b04b9efc7a5ac0f34707dad3d54140c6ab0727fd7a5ac0f34707dad3d5414073adac23fd7a5ac0c96c3590d3d54140667220dafd7a5ac04cef2c8bd3d54140667220dafd7a5ac041bd74eed1d54140780888eefe7a5ac041bd74eed1d54140240a2debfe7a5ac0dcc9f154d1d541404d9aab8b007b5ac0e801e264d1d54140fa9b5088007b5ac0077de9edcfd541402a3a92cbff7a5ac0077de9edcfd54140d03648d2ff7a5ac03f60d4a4cad54140b309302cff7a5ac0bcdddca9cad5414006088b2fff7a5ac0169fa7a6c9d54140e3a7716ffe7a5ac099219fa1c9d5414036a6cc72fe7a5ac0cf262c96c7d54140317903ccfc7a5ac052a92391c7d54140317903ccfc7a5ac0466bfb0dc9d541409713fe56fc7a5ac0342e1c08c9d541409713fe56fc7a5ac0ab64b61ac8d5414044183f8dfb7a5ac01daace0fc8d5414044183f8dfb7a5ac04593d5becad541403251291bfb7a5ac0c815cdb9cad54140d94ddf21fb7a5ac0748703d7cbd541401a7fec3ffc7a5ac07a8cf2cccbd541401a7fec3ffc7a5ac021e5cc1bccd54140bf72ce99fe7a5ac02c1dbd2bccd54140666f84a0fe7a5ac00db0ea07d0d541408aa42776fe7a5ac00db0ea07d0d541408aa42776fe7a5ac0ef0c09cecfd541402bb92f0cfd7a5ac08ad1cec4cfd541402bb92f0cfd7a5ac0b94f3349d1d541400e19ea0bfc7a5ac018586c38d1d54140ea8722eefb7a5ac0eed8be36d1d54140fcc401f4fb7a5ac0b216fabbd2d54140625ffc7efb7a5ac0b81be9b1d2d54140625ffc7efb7a5ac092f1de07d6d54140
  bbox:
  - -105.9219083
  - 35.6701528
  - -105.9215763
  - 35.6705965
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004030 — John Gaw Meem Architects Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Single-story Spanish-Pueblo Revival, 6,576sqft hollow-clay pentile, buckskin stucco, flat roof, modified U-plan with base forming west public elevation, masses of different heights, battered/undulating walls, varied wood casement/door types, courtyard east, white-framed glazed sunroom. Text-embedded photos viewed (west facade, tall casements, sunroom); Photos PDF not digitized.

Nomination availability: Text digitized and read (Section 7, photos embedded and viewed); Photos PDF not digitized (placeholder). Mapillary not used.

## Match decision

Chosen GERS `2838f4f6-e9fb-4291-95e5-41b8f7dfe45f` v2, score 90.0, dist 0.0 m,
area 631 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 90.0 point-in-footprint, named 'Meem Art Building', 631m2 matching 6,576sqft (611m2). No reassignment.
Anchor = footprint ring vertex-mean (-105.92171720540541, 35.67036525945946), never the NRHP point
(-105.92182699999995, 35.67033200000003).

## Model / stages / palette / heights

1. Massing: Modified U-plan, west base and side wings. Envelope 45.1×27.6 m at 90° in footprint frame, centre offset (1.0,2.3) from anchor.
2. Openings/features: Tall casements and entry on west facade.
3. Refinement: Glazed sunroom bay, chimney.

Heights eave 3.9 m / total 4.4 m: Single-story varied masses from Section 7; Overture height 3.70m consistent.
Gaps/inference: 1996 additions included in footprint not distinguished; battered walls approximated straight; courtyard paving omitted.

## Judge reviews

# Independent judge — 100004030 John Gaw Meem Architects Office (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`100004030-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 4/3/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: Battered/undulating walls and varied casements are simplified; sunroom is a token white box
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Modified U-plan with east courtyard, varied mass heights and named 631 m2 footprint matching 6,576 sq ft are strong. Buckskin stucco texture fits; openings are sparse but regular, and the glazed sunroom at least registers. Flat parapet caps are correct form.
