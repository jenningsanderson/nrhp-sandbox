---
nrhp_ref: '77000930'
name: Val Verde Hotel
state: new-mexico
county: socorro
city: Socorro
address: 203 Manzanares St.
gers_id: b2769f3c-8009-4c95-ad2d-43ec760502f1
overture_version: 2
status: finished
held_reason: null
lon: -106.89006792
lat: 34.05790993
eave_height_m: 4.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000930
sculpt: sculpt.py
anchor:
  lon: -106.89006792
  lat: 34.05790993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ec7f25fcf7b85ac0b646a9296e074140df52ce17fbb85ac0f84fdc966d074140cd018239fab85ac052c6aea36007414081841733f8b85ac099165003610741403f92edd7f8b85ac023090ca36a07414004abeae5f7b85ac0f3b281cf6a074140639c1ac3f7b85ac0127640c868074140c4375ecbf5b85ac006c886246907414064462eeef5b85ac0e704c82b6b074140776fa01bf5b85ac0a5715e526b07414024a2f375f4b85ac033c170ae61074140d14dac9df2b85ac015d6d70462074140e39ef87bf3b85ac038dd0dfd6e0741403b3aae46f6b85ac0861e317a6e0741405898744af6b85ac0928433ae6e074140407e80fff7b85ac0c2acab5d6e074140ec7f25fcf7b85ac0b646a9296e074140
  bbox:
  - -106.8903255
  - 34.0576367
  - -106.8898081
  - 34.0580746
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
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000930 — Val Verde Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo patio/mid-section viewed. 1919, 140x140ft U-shaped yellow concrete brick, Spanish Mission Revival, three-story central section flanked by one-story wings forming patio, arcade enclosing patio three sides, high arched facade above upper story with flagpole/weathervane, two silver cement domes over portal ends, flat roof canales, French-door entry blue sash, 6/3 windows blue sash.

## Match decision

Top candidate score 61.1 name exact dist 3.9m area 1289.1m2 45x44m fits 140ft square; accepted. U modelled with open patio void.
Chosen GERS `b2769f3c-8009-4c95-ad2d-43ec760502f1` v2, area 1289.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89006792, 34.05790993), never the NRHP point (-106.88998735299998, 34.05786012400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 44.8×43.1 m frame (u at 96.4°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 4.2 m / total 11.0 m from nomination form and photo proportion.
Gaps/inference: Patio arcade simplified to arch row; canales/urns not modelled. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Three-story central Mission facade raised (centre block 8.6 to 9.4m, parapet tiers and flagpole shifted up, facade arches enlarged) and patio wings demoted 4.2 to 3.85m so the centre dominates as in the photo.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Three-story central Mission facade built on the patio face of the centre block (stepped high arched parapet, flagpole, three regular rows of arched blue-sash openings and rondel); arcade with arched openings, porch roofs and columns enclosing the patio on three sides; silver domes on drums over both portal ends; parapeted flat wing roofs (panelized, no slabs/pyramids) with canales and regular outer windows. Remaining: wing interiors/room rhythm inferred, dome silver rendered via roof material colour.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
