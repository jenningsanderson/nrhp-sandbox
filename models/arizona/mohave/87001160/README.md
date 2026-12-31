---
nrhp_ref: '87001160'
name: Anderson, R. L., House
state: arizona
county: mohave
city: Kingman
address: 703 E. Beale
gers_id: 40453068-145f-4d92-909f-0b5c78edb32e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0470391
lat: 35.18889494
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001160
sculpt: sculpt.py
anchor:
  lon: -114.0470391
  lat: 35.18889494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ca59338d01835cc00bda9a632f9841400a88a47103835cc0be22ae5230984140a48ee96404835cc0493206312b9841406460788002835cc0022a1c412a984140ca59338d01835cc00bda9a632f984140
  bbox:
  - -114.0471432
  - 35.1887895
  - -114.0469697
  - 35.1889747
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001160 — Anderson, R. L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

R.L. Anderson House, 703 E Beale, only brick bungalow in Kingman MRA: low-pitched hipped roof wide open soffit, exposed roof rafters, decorative false beams under porch gable, partial-width gabled porch on square columns (Text PDF resubmission Section 8 read; Photos PDF facade photo viewed).

## Match decision

Chosen GERS `40453068-145f-4d92-909f-0b5c78edb32e` v4, score 38.5, dist 1.5 m,
area 198.6 m², sources ['Microsoft ML Buildings']. score38.5 d1.5m area198.6 margin3.2 over 131.6m2 neighbour.
Anchor = footprint ring vertex-mean (-114.04703910, 35.18889494), never the NRHP point
(-114.04714868399998, 35.188848750000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×15.0 m block on footprint axes (u at 163.1°,
   front at +v), hip roof, 1 floor(s), eave 3.4 m / total 5.2 m.
2. Openings/features: front bays [0.25, 0.78], door at t=0.52, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (gableporch), documented features in sculpt.py Stage 3,
   foundation band; wall texture brick, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): red brick, full front porch under hip extension on square columns, false beams under porch gable, exposed rafters. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 87001160 Anderson, R. L., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/87001160-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Only brick bungalow in Kingman MRA but walls read tan; full front porch under main hip reduced to gabled entry porch, false beams/rafters absent
footprintProblem: none

## Critique
Nomination/photo: low-pitched hip roof wide open soffit, exposed rafters, decorative false beams under porch gable, partial-width gabled porch on square columns, brick. Render hip+front gable porch massing matches photo; brick colour/texture and porch extent weak, footprint margin 3.2.

## Regression / detail check
Openings regular; porch-gable silhouette correct; rafter/false-beam detail missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/87001160-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Only brick bungalow in Kingman MRA but walls still read tan, not red brick
footprintProblem: none

### Critique
Full front porch under hip extension on square columns, false beams and exposed rafters added; low hip massing matches photo. Brick colour/texture absent, beams/rafters tiny, openings sparse.

### Regression / detail check
Dark foundation slash is a detail regression; porch-gable/hip silhouette correct, windows regular.
