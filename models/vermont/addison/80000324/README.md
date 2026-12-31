---
nrhp_ref: '80000324'
name: Hand's Cove
state: vermont
county: Addison
city: Shoreham
address: SW of Shoreham
gers_id: cbfb0988-8227-4a98-b1e1-f2d5e79981ae
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Shortened brick
  main block, clapboard east ell with gabled dormers, open Doric porch, marble lintels and semi-elliptical
  gable window fix the stage-3 stretched-brick/solid-porch discrepancy; still held because the multi-ell
  complex remains messy, brick/clapboard distinction is weak, and the earlier frame house is excluded.
lon: -73.36184133888888
lat: 43.867653955555554
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000324
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Shortened brick
    main block, clapboard east ell with gabled dormers, open Doric porch, marble lintels and semi-elliptical
    gable window fix the stage-3 stretched-brick/solid-porch discrepancy; still held because the multi-ell
    complex remains messy, brick/clapboard distinction is weak, and the earlier frame house is excluded.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
footprint_problem: 'complex: brick house+ells modelled, frame house separate'
sculpt: sculpt.py
anchor:
  lon: -73.36184133888888
  lat: 43.867653955555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000003f7c4f9b275752c0f7ff160912ef45400921d6d1275752c02b0da1ef13ef4540bb4f4475295752c037bb5a9313ef454038712832295752c09ee85f3711ef4540c817a364285752c080cfb46911ef4540fd721c2e285752c0abca63720fef4540190a8e812b5752c0f3aa73b10eef454067a7d5462b5752c07cae5ba90cef4540cda090532a5752c05f95b0db0cef4540eab93b212a5752c0fa038afd0aef4540e5304e32285752c08f4d976a0bef4540df597160285752c0b2ef2f270def45400a809653275752c04c101a660def454010858549275752c00b4f9e680def4540c9659247265752c0e73004a50def4540047e4397265752c0818d356d10ef4540e01a8e9d265752c09e3017a710ef4540e66498c9265752c0096b083312ef45403f7c4f9b275752c0f7ff160912ef4540
  bbox:
  - -73.3620304
  - 43.8675229
  - -73.3617114
  - 43.8677959
publishable: false
---

# 80000324 — Hand's Cove

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Hand's Cove brick house 1841-42: 2.5-story 3x3-bay, entrance right side of gable-front south elevation, 7-course American common bond, shallow slate gable, moulded box cornice returns (Sec.7).
- Semi-elliptical multi-paned gable window, marble lintels, pilastered door, outside west chimney c.1955 with 1-story 2-bay Doric porch.
- 1.5-story clapboard east ell with gabled dormers and further ells; earlier frame house 38x30ft near shore is separate footprint, not modelled.

## Match decision

reassigned within NRHP polygon: cbfb0988 complex is brick house+ells; d6c5f1ad is earlier frame house. Chosen cbfb0988-8227-4a98-b1e1-f2d5e79981ae score 30.0, dist 248.5m,
area 367.3m2, Overture height 8.5, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-73.36184133888888, 43.867653955555554), never the NRHP point [-73.36505592977427, 43.86716259641873].
Footprint problem: complex: brick house+ells modelled, frame house separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 8.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.0,
footprint_fit 2.5). Identity: reassigned within NRHP polygon (score 30.0, polygon-overlap 1.00).
Largest discrepancy: Brick main block stretches 22.2m through the ells and the 1.5-story clapboard east ell is given the same brick texture; gabled dormers, marble lintels, semi-elliptical gable window and Doric porch do not read, earlier frame house excluded.

Stage-5 changes, addressing that discrepancy first: Brick main block shortened so it no longer stretches 22.2 m through the ells; east ell rebuilt as a clapboard (trim-material) 1.5-story volume with gabled dormers instead of brick texture; solid porch box replaced by an open Doric porch with columns and entablature; marble lintels over the front sash and a wide semi-elliptical multi-paned gable window replacing the disc. Earlier frame house remains excluded (separate footprint).

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
