---
nrhp_ref: '100009143'
name: Waiteville School
state: west-virginia
county: monroe
city: Waiteville
address: 1735 Rays Siding Rd.
gers_id: 60b85da7-4d43-48cc-9526-271590db32e0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.41991158
lat: 37.47140418
eave_height_m: 4.6
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009143
anchor:
  lon: -80.41991158
  lat: 37.47140418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008356bb81dd1a54c099558e7f55bc4240ca198a3bde1a54c0e322ade75abc42401b907351e31a54c0147f6f2e59bc4240d4cca497e21a54c05e7127c753bc42408356bb81dd1a54c099558e7f55bc4240
  bbox:
  - -80.4201244
  - 37.4713067
  - -80.4197697
  - 37.4715242
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009143 — Waiteville School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

SUBSTITUTE (NPS placeholders): Wikipedia/PAWV labelled substitute - 1950 one-story front-gabled concrete-block schoolhouse, simple metal roof, cupola with bell, auditorium/kitchen. Footprint 522m2 rectangle 28x18.7m; front-gable read on short end, model long block with front gable bay + cupola, flag large footprint vs one-room description.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/100009143-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 522.8m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: large footprint; substitute evidence.
Anchor = footprint ring vertex-mean (-80.41991158, 37.47140418), never the NRHP point [-80.41992432799998, 37.47140415300004].
Footprint 522.8 m2, dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (stone), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 4.6 m, total 10.9 m. One story, front gable + cupola (substitute); Overture h3.52 low.
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 2.90 (3.0/3.5/3.0/2.5/2.5); largest discrepancy: 522m2 footprint is far larger than the substitute one-story school description and front gable reads as long hip-like roof; concrete block given stone texture
5. Stage-5 fix: Concrete-block material corrected (ashlar block-course texture + block banding, not stone); stepped taller front-gable auditorium section distinct from lower rear classroom block; enlarged cupola with arched bell openings all faces and bell on the front ridge; centred double door under pedimented porch. 522 m2 footprint still too-big vs substitute description - held.

## Stage-5 fix (fixer did not judge)

Concrete-block material corrected (ashlar block-course texture + block banding, not stone); stepped taller front-gable auditorium section distinct from lower rear classroom block; enlarged cupola with arched bell openings all faces and bell on the front ridge; centred double door under pedimented porch. 522 m2 footprint still too-big vs substitute description - held.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 100009143 Waiteville School

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Long one-story block, regular openings and small cupola present, but scale/footprint and material contradict substitute evidence.

Final scores: 3/3.5/3/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: 522m2 footprint is far larger than the substitute one-story school description and front gable reads as long hip-like roof; concrete block given stone texture
footprintProblem: too-big
