---
nrhp_ref: '75001827'
name: Wendover Air Force Base
state: utah
county: tooele
city: Wendover
address: S of Wendover off U.S. 40
gers_id: 003b2f42-a278-4770-a24e-8d28f0046fee
overture_version: 1
status: held
lon: -114.02933433999999
lat: 40.728229039999995
eave_height_m: 9.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001827
anchor:
  lon: -114.02933433999999
  lat: 40.728229039999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000006d54a703d9815cc00a8fec003e5d444019879fa4e5815cc0fe840e153e5d444043064da6e5815cc023f197bb3b5d44400861c9b0e5815cc0d7b8a3a42c5d44401a6d5512d9815cc060408a952c5d44406d54a703d9815cc00a8fec003e5d4440
  bbox:
  - -114.0296442
  - 40.7279231
  - -114.0288705
  - 40.7284571
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: merged
---

# 75001827 — Wendover Air Force Base

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Wendover Air Force Base record: matched building is Enola Gay Hangar only, rest of base complex NOT modelled. Photo viewed: large arched hangar with sliding doors, adjoining low frame buildings taxiway. Hangar form from photo/footprint; nomination text history-focused.

## Match decision

Score 120 point-in named 'Enola Gay Hangar', 3821.8m2 65x59m; complex record, identity held, other base buildings flagged not modelled.
Anchor = footprint ring vertex-mean (-114.02933433999999, 40.728229039999995), never the NRHP point [-114.02929126799995, 40.72817733200003].
Footprint 3821.8 m2, dist 0.0 m, score 120.0, sources ['OpenStreetMap'], name 'Enola Gay Hangar'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 9.0 m, total 14.5 m. Eave 9.0m hangar walls, arch top 14.5 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Hipped/gable cap replaced with segmented arched hangar profile to 14.5m, full-height sliding-door panels with vertical divisions both ends, adjoining low frame building retained/flagged; rest of base not modelled.

## Judge reviews

# Independent judge — 75001827 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Enola Gay Hangar arch is modelled as a low hipped/pyramidal roof with small doors; arched profile and large sliding hangar doors are absent, rest of base not modelled.
footprintProblem: complex-partial (base record; named hangar footprint only)

Fix instructions: Rebuild true arched hangar profile to 14.5 m with full-height sliding doors and adjoining low frame buildings flagged/modelled separately.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Segmented arch now present but sliding doors weak with open gaps; rest of base not modelled
footprintProblem: complex-partial (base record; named hangar footprint only)
Regression check / justification: Regression: door panels gapped/overlapping, arch silhouette improved, no float. Complex-partial, HELD.
