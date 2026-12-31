---
nrhp_ref: '74000038'
name: Greene-Bowen House
state: rhode-island
county: Kent
city: Warwick
address: 698 Buttonwoods Ave.
gers_id: 38821ac3-cde9-45c0-bd2c-7b4eb38fbb48
overture_version: 4
status: held
lon: -71.4213259
lat: 41.6908352875
eave_height_m: 5.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000038
sculpt: sculpt.py
anchor:
  lon: -71.4213259
  lat: 41.6908352875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bed64a8df5da51c046d9b6836cd8444029cfbc1cf6da51c0aab294d16dd8444065bcf781f5da51c0fd6838656ed844408200193af6da51c014d3e01170d84440e0754710f8da51c0dff3684f6ed8444034d36295f7da51c09ec25b316dd844402d6c17e4f8da51c087e2e9f06bd8444051d26817f8da51c0e28f47156ad84440bed64a8df5da51c046d9b6836cd84440
  bbox:
  - -71.4214411
  - 41.6907374
  - -71.4212346
  - 41.6909201
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: too-big
review_status: sculptor only, awaiting independent judge; no score claimed
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 40fd07a2-5597-47f6-ab40-8f8f173d5d28
  judge_agent: 1b6e5026-c6a8-4a8b-86ba-ce75e9c07049
  fix_agent: 0767fcac-23d0-4074-92d1-7b6c9f21064e
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000038 — Greene-Bowen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Fones Greene House c.1715: two-storey core 27x27ft facing south, one-storey mid-18th-c. additions; brick chimney stack nearly fills west side (6x21ft, Flemish bond painted bone white like clapboard exterior).
- West one-storey lean-to 10x27ft; second 6ft lean-to across back; lowered gable pitch creating classic saltbox profile; 6/6 sash south elevation; heavy oak post-and-beam, brick nogging.
- Photos from SW and NW: white clapboard, dark roof, west lean-to shed roof, south door + two windows/floor east of chimney, long north lean-to, late-19th-c. cottage separate in background (not modelled as historic core).

## Match decision

Chosen nearest 38821ac3 score 63.5 dist 6.5m polygon-overlap 1.00 area 170.1m2 (>=34). Outline larger than 27ft core+lean-tos (merged later mass east/north, modelled low subordinate, unverified). Rejected 17769434 (40.5, 29.5m, 125.8m2) farther north as cottage/barn on property. Identity: strong for west/south core, footprint merged.
Chosen GERS 38821ac3-cde9-45c0-bd2c-7b4eb38fbb48 (Overture version 4, score 63.5,
dist 6.5m, area 170.1m2). Anchor = footprint ring vertex-mean
(-71.4213259, 41.6908352875), never the NRHP point (-71.42147175744961, 41.69072103612827).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Core eave 5.9m ridge 8.6m (2 storeys + saltbox roof, photos); lean-tos 2.9-3.4m; Overture height 5.15m close to eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.
5. Stage-5 fix (independent judge mean 2.80, FAIL, merged footprint):
merged east/north mass subordinated — lowered to 2.7 m, set back, shed roof
instead of 5.0 m gable — so the 27x27 ft saltbox core + west lean-to + back
lean-to read as in the SW/NW photos (mass not removed: unverified, footprint
retained); west stone-ender stack capped at ridge height (8.8 m cap slab +
flue) instead of a plain slab to 9.3 m; south front made readable with trim
frames, door surround and steps (door + two windows/floor east of chimney);
saltbox gable ends closed over the back lean-to profile; lean-to pitches
checked (west shed rises to core, long back slope). Regression: south bay
rhythm unchanged, windows regular. Candidate = rounds/stage-5.gltf, rebuilt
`uv run python sculpt.py` exit 0, render.png stage-5. Awaiting independent
re-judge; held/publishable unchanged.

## Judge reviews

# Independent judge — 74000038 Greene-Bowen House

Final scores: massing 2.5, openings 3.0, features 2.5, materials 3.5, footprint 2.5, mean 2.80
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Merged east/north mass (7.4x12 m gabled block) dwarfs the 27x27 ft saltbox core and its lean-tos, destroying the classic saltbox profile seen in both photos; the west stone-ender chimney stack rises above the ridge as a plain white slab.
footprintProblem: merged

## Justification
Identity strong for west/south core (polygon overlap) but footprint merged with unverified later mass. Regression/detail: stage-3 = candidate; saltbox roof quads present in code but masked by east block; windows regular in code.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Verify/subordinate or remove the merged east mass so the core+west lean-to+back lean-to read as in photos; cap chimney stack at documented height/profile; restore south door + two windows/floor east of chimney as the readable front; check lean-to roof pitches against SW/NW photos.

## Re-judge (stage-5) — independent

Final scores: massing 3.0, openings 3.0, features 3.0, materials 3.5, footprint 2.5, mean 3.00
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Saltbox core, west/back lean-tos and readable south door + two windows/floor now read, but the subordinated merged east/north mass is still a large blank shed-roof block rivalling the 27x27 ft core in plan, and the west stone-ender stack still rises above the ridge as a plain white slab with an odd cap frame vs the SW/NW photos.
footprintProblem: merged

Regression: candidate = rounds/stage-5.gltf (md5 match); south bay rhythm unchanged, windows regular, lean-to pitches plausible; no added ornament without evidence. Extra lean-to door on the visible west face should be verified against photos next round.
Judged independently from prior JUDGE/README/sculpt.py, cache-kent-3 nomination text/photos (sheet viewed), and judge-render-stage5.png rendered from candidate.gltf for this re-judge; candidate hash-checked against rounds/stage-5.gltf.
