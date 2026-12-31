---
nrhp_ref: 89002056
name: Killicut--Way House
state: new-hampshire
county: hillsborough
city: Nashua
address: 2 Old House Ln.
gers_id: 59749349-0e05-4136-9c7d-ea4cb01d4155
overture_version: 2
status: finished
held_reason: null
lon: -71.47014875
lat: 42.731886383333325
eave_height_m: 3.3
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002056
sculpt: sculpt.py
anchor:
  lon: -71.47014875
  lat: 42.731886383333325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009b159ba017de51c04871e9f3ac5d4540f5f3a62215de51c00db55cecac5d4540d795e01e15de51c0708802c7af5d45404da665ff17de51c0d6c33cd0af5d45407725130118de51c05fdb91a0ae5d4540dcd6169e17de51c0ca1bbb9fae5d45409b159ba017de51c04871e9f3ac5d4540
  bbox:
  - -71.4702151
  - 42.7318397
  - -71.4700391
  - 42.7319279
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002056 — Killicut--Way House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: assumptive match: nearest isolated footprint 21.6m, Cape plan+extension notch; identity_held. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Killicut-Way House: 1.5-story Cape Cod, wood-shingle walls to near ground over plank exterior, fieldstone foundation obscured, asphalt gable roof, large central brick chimney with projecting top courses, windows/doors close under eaves, small rake/eave projection; south facade 3 bays, central vertical-board door with iron hinges + 4-light transom, 6/6 sash (orig 6/9); lower gable extension projecting rear of west side (borning room/pantry) with single 6/6 gable window; west main elevation 1 window south of projection + 3 attic windows; east gable door + 2 attic windows. Photo 1 south+east viewed.

## Match decision

Chosen 59749349 125.5m2 dist21.6m score18.4, 12.4x9.7m main + west rear extension notch matching Cape+extension plan, nearest footprint, no competitor within 259m; 2 Old House Ln convergence by isolation/size/plan. Assumptive, identity_held. Identity: assumptive. Score 18.4, dist 21.6 m,
area 125.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.47014875, 42.731886383333325), never the NRHP point
(-71.47037566599994, 42.73208386300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted volumes and roof/tower forms per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/dormers/steps as documented; lettering not modelled.
4. Judge gate: 4/3/3/4/3 = 3.40, HELD. Largest discrepancy: south facade door + three windows breaking the documented 3-bay rhythm.
5. Fix round: south facade rebuilt as documented 3 bays: central door under the chimney (transom + steps moved with it) flanked symmetrically by one 6/6 sash each side; asphalt roof darkened (read too light). Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 3.3 m / total 7.2 m. Eave 3.3m/total 7.2m ridge (chimney 8.0m), 1.5-story Cape steep roof from photo.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 89002056 Killicut--Way House
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: South facade has door plus three windows, breaking the documented 3-bay rhythm; remove/reposition one sash so the central door is flanked symmetrically.
footprintProblem: unsure-match
1.5-story Cape massing, steep gable, lower west-rear extension and large central brick chimney match Section 7/Photo 1.
East gable door with two attic windows and west attic trio are present; openings sit close under eaves as documented.
Wood-shingle palette and asphalt roof are right in sculpt values (renderer ignores wall texture); roof reads light.
Identity scrutiny: assumptive 21.6 m nearest footprint, but Cape-plus-extension notch, size and 259 m isolation converge; footprint capped at 3.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Assumptive identity caps footprint fit; door board/hinge detail and rear openings remain plain/invented.
footprintProblem: unsure-match
South facade is now the documented 3 bays: central door under the large central chimney, transom/steps moved with it, one 6/6 sash symmetrically each side close under the eaves.
Darkened asphalt roof corrects the light stage-3 read; window regularity preserved, no regression, improvement from prior mean 3.40.
