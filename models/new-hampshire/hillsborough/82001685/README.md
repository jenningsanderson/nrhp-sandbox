---
nrhp_ref: 82001685
name: Varney School
state: new-hampshire
county: hillsborough
city: Manchester
address: 84 Varney St.
gers_id: e9363125-aca5-4416-a965-e94f5e1814d0
overture_version: 2
status: held
lon: -71.478395375
lat: 42.980159875
eave_height_m: 9.5
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001685
sculpt: sculpt.py
anchor:
  lon: -71.478395375
  lat: 42.980159875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000210000009e9218a99cde51c06c5d6a847e7d45408b21ef0b9ede51c0017965cd7e7d45405c9d52149ede51c08aa427767e7d454043835ec99fde51c0bfb7e9cf7e7d454084b70721a0de51c01a3d6d437b7d4540f5e27acaa0de51c0f0ebd1657b7d45407edd8e15a1de51c081b22957787d4540972595849fde51c0875bf404787d45400294d0a79fde51c0c950ba99767d4540c6d4a766a0de51c088bd50c0767d45400d0e40b4a0de51c0664f029b737d45409c830c89a0de51c00014c891737d45404fcfbbb1a0de51c0d26751e9717d4540197442e8a0de51c0602239f4717d4540f583ba48a1de51c02159c0046e7d454079b0c56e9fde51c0b08971a36d7d4540494332899fde51c0d4939e8e6c7d45401ac5cd049ede51c0997bed3e6c7d4540d9ec48f59dde51c0f86981e26c7d4540f33d23119ade51c0b18fa9166c7d4540ed80eb8a99de51c0c6d33c91717d45407a2cc7759dde51c0372dc25e727d4540a4946b659dde51c0fb56900b737d4540755b22179cde51c04ef9c6c6727d4540c2e160ca9bde51c0b22891e9757d4540fd8348869cde51c070952710767d4540bc94ba649cde51c0f8e8c369777d4540a56f2dee9ade51c07c0f971c777d45401c7519a39ade51c0c1c991297a7d45401c446b459bde51c003b91f4b7a7d45403a2f04ef9ade51c0ae388bcd7d7d4540396ee7b19cde51c0a28ad1297e7d45409e9218a99cde51c06c5d6a847e7d4540
  bbox:
  - -71.478594
  - 42.9798611
  - -71.4781215
  - 42.9804325
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001685 — Varney School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1890 red brick, rock-faced granite trim, high basement granite plinth, stepped brick cornice; 2.5-story cross-plan main (north) slate hip, 2 dormers/elevation, central pavilion granite arch entry, 4 windows 2nd/3rd, panelled gable semicircular light, square bell tower hip roof copper finial; 2-story flat-roof rear wing south. Photo facade: brick mass, steep slate roofs, chimneys, small tower right.

## Match decision

Chosen GERS `e9363125-aca5-4416-a965-e94f5e1814d0` v2, score 79.1, dist 3.4 m,
area 1634 m², sources OpenStreetMap, Microsoft ML Buildings. score 79.1, dist 3.4m, 1634m2, named Varney School Apartments.
Identity: confident.
Anchor = footprint ring vertex-mean (-71.478395375, 42.980159875), never the NRHP point
(-71.47815314799993, 42.98030800300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

5. Stage-5 fix (judge 3.20, largest: sprawling flat rear/SE ranges): rear wing and SE/SW ranges lowered (6.4/5.2 m), inset/shrunk, parapet bands + regular south/east windows clarify them as subordinate; bell tower enlarged (total 17.6 m) with arched opening so cross-plan main + tower dominate.

Heights eave 9.5 m / total 17.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001685 Varney School
Judge agent: separate judge
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Shrink/clarify sprawling flat rear/SE ranges so cross-plan main block and bell tower dominate.
footprintProblem: complex
Cross-plan hip main, pavilion and tower present, but 1634m2 footprint rear ranges sprawl and flatten composition vs photo.
Pavilion 4-window tiers and granite arch present; side/rear bays sparser and less regular.
Bell tower with pyramid/finial, dormers, chimneys, cornice/plinth bands present but tower small.
Red brick/granite/slate palette correct. Named footprint, but complex includes large rear ranges.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Cross-plan main roofs still read as broad flat slabs; steepen/articulate hips and dormers so the 1890 school dominates the rear ranges.
footprintProblem: complex
Improvement vs prior 3.20: rear/SE/SW ranges lowered, inset and parapet-banded with regular south/east windows; bell tower enlarged with arched opening to 17.6 m.
Regression check vs stage 3: rear-range windows are regular (not irregular complexity), tower pyramid/finial silhouette is documented; invented rear fenestration is plausible but evidence-thin.
Named 1634 m2 complex footprint still sprawls, so footprint fit stays 3 and mean remains below the pass bar.
