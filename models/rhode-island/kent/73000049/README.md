---
nrhp_ref: '73000049'
name: Clapp, Silas, House
state: rhode-island
county: Kent
city: West Warwick
address: E. Greenwich Ave.
gers_id: c4adee0c-2aa6-4897-bd89-1078036ae6fc
overture_version: 4
status: held
lon: -71.513414725
lat: 41.673730275
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000049
sculpt: sculpt.py
anchor:
  lon: -71.513414725
  lat: 41.673730275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b24d85d3dde051c011f637b23cd64440d68228a9dde051c053a97e4a3ad6444067f0f78bd9e051c0f4588eeb3ad6444097b9afb9d9e051c0feccc5843dd64440cb3c0334dbe051c0e129e44a3dd644408a929048dbe051c06f545d763ed6444006ae3c92dce051c08d6d08443ed64440f459547adce051c0b11b11e73cd64440b24d85d3dde051c011f637b23cd64440
  bbox:
  - -71.5135392
  - 41.6736539
  - -71.513278
  - 41.6737812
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

# 73000049 — Clapp, Silas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1804 main block 31 x 35.5 ft, 2.5 storeys, cut fieldstone foundation, timber frame clapboarded cedar front / shingled elsewhere, wood-shingled gable roof, one central brick chimney (9ft sq 1st floor, 6ft 2nd).
- Entrance broken dentilled pediment on fluted pilasters, semicircular leaded fanlight, moulded keystone; 6/6 sash, splayed flat lintels, no main cornice moulding/returns; faces south; 12x12ft c.1900 ell at rear NE corner.
- Photo from south-west: dark walls, white-trim windows, five-bay south front with door right of centre, two windows/floor + garret pair on west gable end, low ell to east rear. Corn crib east not modelled.

## Match decision

Chosen nearest c4adee0c score 30.1 dist 9.9m (<=25m assumptive, E. Greenwich Ave frontage, flagged) area 204.5m2. Rejected 8e36cd7a (26.9, 13.1m, 118m2 rect east) as neighbouring building: published coords 41.67361,-71.51361 fall at west end of chosen outline, whose west block = 31x35.5ft main house + rear ell, east strip merged later addition/carriage mass (modelled low, unverified). Identity: assumptive but convergent, footprint merged.
Chosen GERS c4adee0c-2aa6-4897-bd89-1078036ae6fc (Overture version 4, score 30.1,
dist 9.9m, area 204.5m2). Anchor = footprint ring vertex-mean
(-71.513414725, 41.673730275), never the NRHP point (-71.51316936599994, 41.673634598000035).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m ridge 9.4m from 2.5 storeys/photo; Overture height 5.57m not total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.
5. Stage-5 fix (independent judge mean 3.00, FAIL, merged footprint):
unverified east strip subordinated — lowered to 2.6 m, set back from the
south front, shed roof — so the historic house dominates (strip not removed:
no imagery in cache to verify it, footprint retained); main block corrected
to documented 35.5 x 31 ft (10.8 x 9.45 m), ell/chimney/windows shifted
accordingly; white trim frames + splayed lintels + sills on every south
window; broken dentilled pediment, fluted pilasters, moulded keystone and
fanlight mullion at entrance; shingle course bands on non-front elevations,
clapboard front kept; chimney cap reduced; dead pass-loop removed.
Regression: 5-bay south rhythm and door right of centre unchanged, windows
regular. Candidate = rounds/stage-5.gltf, rebuilt `uv run python sculpt.py`
exit 0, render.png stage-5. Awaiting independent re-judge; held unchanged.

## Judge reviews

# Independent judge — 73000049 Clapp, Silas, House

Final scores: massing 3.0, openings 3.5, features 3.0, materials 3.0, footprint 2.5, mean 3.00
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: The unverified merged east strip is modelled as a second house-length gabled mass rivalling the 31x35.5 ft main block, so the historic house no longer dominates; match is assumptive-nearest (score 30.1) with that strip unverified.
footprintProblem: merged

## Justification
Identity assumptive but convergent (published coords at west end of outline); footprint merged. Regression/detail: stage-3 = candidate; south 5-bay rhythm present in code with door right of centre, windows regular; chimney cap oversized in render; dead pass-loop in sculpt.py is harmless but should be cleaned.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Verify the east strip (later addition/carriage mass?) against imagery/footprint history and subordinate or remove it; confirm main-block orientation/dimensions; add white window trim and splayed lintels (only 3 trim boxes now), broken dentilled pediment/fluted pilasters/fanlight detail at entrance; shingle texture on non-front elevations, not clapboard everywhere.

## Re-judge (stage-5) — independent

Final scores: massing 3.0, openings 3.5, features 3.5, materials 3.0, footprint 2.5, mean 3.10
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Main block now documented 35.5x31 ft with white trim/splayed lintels, broken pediment/pilasters/fanlight and shingle courses, but the unverified merged east strip, though lowered to a 2.6 m shed, still spans a house-length of plan and dominates the footprint; its identity remains unverified and the assumptive-nearest match (score 30.1) is unresolved.
footprintProblem: merged

Regression: candidate = rounds/stage-5.gltf (md5 match); 5-bay south rhythm, door right of centre and regular windows unchanged vs stage-3/photo; dead pass-loop removed; no over-complication. Chimney cap still slightly oversized.
Judged independently from prior JUDGE/README/sculpt.py, cache-kent-3 nomination text/photos (sheet viewed), and judge-render-stage5.png rendered from candidate.gltf for this re-judge; candidate hash-checked against rounds/stage-5.gltf.
