---
nrhp_ref: 03000738
name: Brock Hill Schoolhouse
state: vermont
county: Orange
city: Newbury
address: North Rd.
gers_id: 954d4bc8-8f6b-485b-bccf-b1d645f4317e
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; White-cedar roof,
  2/2 window pairs on south/north/west, central east door and flagpole now match photos, and woodshed/privy
  is distinguished by two south doors and north privy lean-tos. Remaining: roof renders cream/tan rather
  than white cedar, woodshed doors and lean-to roofs are near-black where photos show white doors and
  a dark main woodshed roof, foundation band is black, and identity remains assumptive so footprint fit
  cannot pass.'
lon: -72.1408556
lat: 44.0999945
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000738
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; White-cedar roof,
    2/2 window pairs on south/north/west, central east door and flagpole now match photos, and woodshed/privy
    is distinguished by two south doors and north privy lean-tos. Remaining: roof renders cream/tan rather
    than white cedar, woodshed doors and lean-to roofs are near-black where photos show white doors and
    a dark main woodshed roof, foundation band is black, and identity remains assumptive so footprint
    fit cannot pass.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: assumptive identity (score<34); outline inflated over documented 20.5x24.5ft; woodshed
  footprint separate GERS included
sculpt: sculpt.py
anchor:
  lon: -72.1408556
  lat: 44.0999945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da2e7e64040952c0eb19c231cb0c46409f4a17ac020952c0e5284014cc0c4640d58beb29030952c0ba2d910bce0c46400f7052e2040952c0c11e1329cd0c4640da2e7e64040952c0eb19c231cb0c4640
  bbox:
  - -72.1409231
  - 44.099951
  - -72.1407881
  - 44.100038
publishable: false
---

# 03000738 — Brock Hill Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.10/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

1850 one-room Greek Revival schoolhouse 20ft6x24ft6, 2x2 bay, central entrance east gable end, wood frame/weatherboard painted white, front gable medium pitch, wide undecorated trim, cornice returns (Sec.7). Panel door with large single light; two windows each on south/west/north. 1864 combination woodshed/privy 20ft north, faces south, second contributing building (CB=2). Photos viewed: school+woodshed from road, side, woodshed gable.

## Match decision

assumptive nearest 17.3m score 22.7 (<34), size 63m2 vs documented 47m2 inflated, on North Rd east-facing; woodshed candidate 10569032 (25.2m, 21m2, north) taken as extra footprint for CB2; larger 96bbc9b5 (87m) rejected. Anchor = footprint ring vertex-mean (-72.1408556, 44.0999945), never
the NRHP point (-72.14110818699999, 44.09992200200003).
Footprint problem: assumptive identity (score<34); outline inflated over documented 20.5x24.5ft; woodshed footprint separate GERS included.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.4m,
   total 6.4m. Eave 3.4m, ridge 5.8m (Overture height 5.8m), chimney 6.4m; woodshed eave 2.6m ridge 4.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 49933, sha256 9d69c9a7aee4d4b9941c11a529de3d2cd566cf6d76c32d6127b5079dabe6d079.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof
3.5, openings_bays 3.5, features 3.0,
materials_color 3.0, footprint_fit 2.5).
Largest discrepancy: Roof is dark composition colour instead of documented white cedar shingles, front door/window rhythm is offset and sparse versus central east entrance with two 2/2 windows on each of south/west/north, and woodshed/privy reads as a second small house with no privy/woodshed distinction. Identity itself is assumptive, so footprint fit cannot pass.
Identity: assumptive (score 22.7, 17.3m nearest; woodshed candidate taken as CB2, larger candidate rejected). Footprint problem: assumptive identity (score<34); outline inflated over documented 20.5x24.5ft; woodshed footprint separate GERS included.

Stage-5 changes, addressing that discrepancy first: Roof colour changed from dark composition to documented white cedar shingles; 2/2 muntin crosses and trim heads/sills on the south/north/west window pairs, cornice-return frieze bands, door head trim with large single light, concrete step and the wooden flagpole on the east elevation; woodshed/privy distinguished from a second house: two solid south doors (hallway/privy left, woodshed right) with division trim, two attached privy lean-to volumes with shed roofs and small sash-less openings on the north side, fieldstone foundation band. Identity remains assumptive as judged.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (119045 bytes, sha256 e183c0509a24127302c6b73d17bc400f90576382bc207cb9f89260266de5a3c6).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
