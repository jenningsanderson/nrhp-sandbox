---
nrhp_ref: '76001201'
name: La Morada de Nuestra Senora de Guadalupe
state: new-mexico
county: taos
city: Taos
address: E of Taos off U.S. 64
gers_id: 3c3d5c33-6720-414c-b4a8-a4600ccf6fc9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.56352363
lat: 36.40631626
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001201
sculpt: sculpt.py
anchor:
  lon: -105.56352363
  lat: 36.40631626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002700b50710645ac0bf1072deff334240756feaa80f645ac00b462575023442407b9f4f8910645ac0995c31c80234424016c3d50110645ac068846d7a06344240743ba01111645ac02c5217df0634424032d3ac2212645ac083caae6aff334240e50aef7211645ac02a6b4029ff3342403fe0264811645ac04d559055003442402700b50710645ac0bf1072deff334240
  bbox:
  - -105.5636069
  - 36.4062244
  - -105.5634558
  - 36.4064597
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001201 — La Morada de Nuestra Senora de Guadalupe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

La Morada de Nuestra Senora de Guadalupe: flat-roofed adobe religious structure c.88x40ft, walls over 2ft thick replastered adobe/straw, three buttresses c.6x4ft near middle of west wall, small framed wooden bell tower atop north end of roof (bell removed 1970), east rooms added + separate small building, large white wooden cross in east yard, entrance on east, vigas through walls. Photo viewed: long adobe block with bell tower, west/south elevation.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `3c3d5c33-6720-414c-b4a8-a4600ccf6fc9` v4, score 24.8, dist 15.2 m,
area 195.1 m², name None, evidence ['dist 15.2m'].
Top candidate score24.8 dist15.2m area195.1m2, bbox c.13.5x26m - length matches documented 88ft (26.8m); narrower than 40ft because east additions/separate building are outside footprint. Nearest by far (next 268m). Provisional by proximity+length.
Anchor = footprint ring vertex-mean (-105.56352363, 36.40631626), never the NRHP point
(-105.56332310899995, 36.40623571400005).
Footprint problem: east additions not in footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.08×25.87 m plan on footprint axes
   (u at 347.9°, front at +v), flat roof, eave 4.2 m / total 6.4 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 4.2 m / total 6.4 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Open framed bell tower on posts with frame plate/pyramid/cross (was solid cap); east additions stepped with east entrance; stepped west buttresses; small openings on footprint edges; yard cross grounded on plinth and tied to building by low wall. Remaining: east separate building not in footprint.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Outline demoted to a low wall; main block dominant with parapet, east additions demoted, west buttresses tapered in three steps, small shuttered openings enlarged and proud on the west wall, east entrance on the addition face, framed bell tower enlarged with posts, frame plate, bell, pyramid and cross, yard cross enlarged on its plinth tied by the yard wall; stucco with explicit baseColorFactor. Remaining: footprint too narrow for the east separate building, which is not modelled as documented fact.
