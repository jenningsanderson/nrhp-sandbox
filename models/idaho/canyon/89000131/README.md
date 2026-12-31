---
nrhp_ref: '89000131'
name: US Post Office--Caldwell Main
state: idaho
county: canyon
city: Caldwell
address: 823 Arthur St.
gers_id: 2ac864ba-f884-40f1-a911-246f3f6fbc7d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.687305231
lat: 43.665499744
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000131
sculpt: sculpt.py
anchor:
  lon: -116.687305231
  lat: 43.665499744
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007d66fff2ff2b5dc057f5a8ae32d545400a5a924d032c5dc002b7932d37d54540bc8b9c2a042c5dc07963f7d335d5454006eb49aa002c5dc0edbab72231d5454040cfb062022c5dc03012da722ed54540f041be3afd2b5dc09e84888a27d54540ae0d15e3fc2b5dc06380441328d545404b40a77bf82b5dc04eb27a2c22d5454054122395f32b5dc002a0e5d429d54540f9a6446df62b5dc09539a7a32dd54540289b7285f72b5dc0ae539bee2bd54540d9dab1c7fa2b5dc01726f84b30d54540b0027cb7f92b5dc0db9145f531d54540af27ba2efc2b5dc0e5ebd74235d5454013fefb42fe2b5dc0288bb10232d54540666ce866ff2b5dc015489a8933d545407d66fff2ff2b5dc057f5a8ae32d54540
  bbox:
  - -116.6877543
  - 43.6651054
  - -116.6867421
  - 43.6657464
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000131 — US Post Office--Caldwell Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

one-story raised basement original + addition, five-bay original facade flat symmetrical slightly projecting central entry paired flat terra-cotta pilasters above parapet entablature triangular pediment, semi-circular arched entry architrave doors, two semi-circular arched window bays each flanking wing, 1965 northwest addition recessed lower flat five flat-arched bays, red brick terra cotta/marble sandstone basement granite steps iron rails, flat tar roof gable behind pediment red clay tile, side southeast one arched + five flat-arch bays rear loading platform, rear five windows. Photo front southwest.

## Match decision

point-in merged outline score90 area2212m2 87m long; original+1965 addition inset SE/NW at documented bay scale u0..42, far NW merged fabric demoted.
Anchor = footprint ring vertex-mean (-116.687305231, 43.665499744), never the NRHP point
(-116.68692686599996, 43.665258126000026). Overture 2026-12-16.0, GERS 2ac864ba-f884-40f1-a911-246f3f6fbc7d v2,
score 90.0, dist 0.0m, area 2212.4m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -43deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.4 m / total 8.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.29, 0.21, 1], roof [0.34, 0.3, 0.27, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: merged outline contains more than post office; inset position from point/frontage, loading platform simplified. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Demoted merged-fabric slab shrunk from 42x24 m/3.0 m high to 22x16 m/1.45 m, so the original post office plus 1965 addition dominate. footprintProblem: too-big. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.0/4.0/3.5/4.0/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Demoted merged-fabric slab is as long as the original post office and 1965 addition combined
footprintProblem: too-big

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Pedimented entry bay is miniaturised, windows are small, and flat roof slabs dominate the plan
footprintProblem: too-big
