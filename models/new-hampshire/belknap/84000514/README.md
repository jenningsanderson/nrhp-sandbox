---
nrhp_ref: 84000514
name: Meredith Public Library
state: new-hampshire
county: belknap
city: Meredith
address: 50 Main St.
gers_id: 5b043ae6-a465-4f36-bca4-f27333836745
overture_version: 2
status: finished
held_reason: null
lon: -71.5005968909091
lat: 43.655225404545455
eave_height_m: 6.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000514
sculpt: sculpt.py
anchor:
  lon: -71.5005968909091
  lat: 43.655225404545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000885979130de051c02992544bdfd34540355eba490ce051c01dead21aded3454000be254a0ce051c035fe8ef2ddd34540b220de840ce051c0061eceb2ddd345403beddfab0ce051c0d00a0c59ddd345401da622ba0ce051c0b93e07f1dcd34540656c8dad0ce051c0cbf1af8adcd34540653e7b890ce051c02a9ec431dcd345403b7ab2510ce051c0d13e56f0dbd345404196aa590ce051c0919db7b1d9d3454073fedc8607e051c0fcafce8cd9d345406de2e47e07e051c066d01acddbd345409719db1008e051c04e8e4cd1dbd34540d8da560e08e051c06bbb6477dcd34540af4ad86d06e051c0b381cf6adcd34540d9b27c5d06e051c0697baaf9e0d345400ef450db06e051c0bd7905fde0d34540c19b244c07e051c0c2644fa7e1d34540e5d0c72107e051c075c707e2e1d3454020a1c10108e051c0561eee34e3d345404fc939b107e051c0a9a67fa4e3d34540cc9fcac408e051c008d79244e5d34540885979130de051c02992544bdfd34540
  bbox:
  - -71.5007981
  - 43.6550766
  - -71.5003885
  - 43.6554342
publishable: true
footprint_problem: too-small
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
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000514 — Meredith Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Brick Benjamin M. Smith Memorial Library, T plan: 1.5-story hip-roof main block parallel Main St, shallow gable entry pavilion center east facade projecting above cornice, hip rear wing west 2 stories same height; facing brick stretcher bond, granite foundation/watertable, corner pilasters, deep classical entablature modillions/dentils, slate roofs copper gutters; semicircular-arch entry granite plaques/clock pediment, tall 1/1 windows transoms granite sills/lintels, 5 bays east, 3 north/south main; rear wing casements, 2 tall brick chimneys rear main roof. Photo 1 east/south viewed. 1985 expansion in footprint NW not modelled.

## Match decision

REASSIGNED confident identity_held: tranche candidates near offset NRHP point are neighbouring fragments, rejected by size/identity; exact-name Overture footprint 5b043ae6 'Benjamin M Smith Memorial Library' class library in same 2026-12-16.0 release ~130m NW of NRHP point, west side Main St. Footprint includes 1985 expansion, original modelled only.
Anchor = footprint ring vertex-mean (-71.5005968909091, 43.655225404545455), never the NRHP point
(-71.49915631599998, 43.65438943700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.

Heights eave 6.5 m / total 10.0 m. Eave 6.5/total 10.0m from 1.5-story main + hip roof Photo 1 proportion.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84000514 Meredith Public Library
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Account for 1985 expansion footprint or explicitly mask it; entry pavilion needs clock/plaques and deeper projection.
footprintProblem: fragment
T-plan hip main block, rear wing and shallow east entry pavilion match named library footprint.
Five-bay east and three-bay side tall windows plus rear casements are regular.
Chimneys, entablature bands and arched entry present; clock is plain disc, copper/slate contrast weak.
Reassigned exact-name footprint includes expansion not modelled, so footprint fit 3.
