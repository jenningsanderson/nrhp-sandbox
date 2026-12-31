---
nrhp_ref: '91000989'
name: Noble Horse Barn
state: idaho
county: owyhee
city: Murphy
address: Reynolds Cr. 12 mi. SW of Murphy
gers_id: 52e32da9-3f78-4412-ae78-a2a5a3c5e941
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.7537125
lat: 43.21780975
eave_height_m: 7.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000989
sculpt: sculpt.py
anchor:
  lon: -116.7537125
  lat: 43.21780975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000063ee5a423e305dc05303cde7dc9b454077f52a323a305dc0234be658de9b4540ac1c5a643b305dc091ba9d7de59b454098158a743f305dc0f1f62004e49b454063ee5a423e305dc05303cde7dc9b4540
  bbox:
  - -116.75387573242188
  - 43.21767807006836
  - -116.7535400390625
  - 43.21794128417969
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000989 — Noble Horse Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive size-convergence match, nearer buildings rejected. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

Pre-1898 rectangular two-story braced-frame horse barn 75x65x40 ft, gable roof central block, symmetrical dropped shed-roof lean-tos each side, stone foundation, wood shingles, square cupola with gable roof at ridge center, barn-red shiplap white trim, double hay doors upper each gable end with hay track and flanking four-light windows parallel to roof, central track doors lower gable ends, lean-to doors/windows, six rectangular windows each side. Photo gable end viewed.

## Match decision

Chosen GERS `52e32da9-3f78-4412-ae78-a2a5a3c5e941` v2, true dist 71.5 m,
area 515.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Rejected nearer small ranch buildings (120.9 m2 at 31.8 m, 312.5 at 52.1 m): too small for 75x65 ft barn. Chosen 515.8 m2, 24.8x20.6 m at 71.5 m is only footprint matching barn proportions (453 m2 nominal); identity by size convergence, assumptive flagged. NRHP point offset in ranch complex.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.753712500, 43.217809750), never the NRHP point
(-116.75287719399995, 43.21730996800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.8×24.9 m envelope on footprint axes
   (u at 14°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 12.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Lean-to shed roofs continuous into central wall just under eave (no step/gap); cupola enlarged to square louvered gabled form at ridge centre; white X-bracing and frame rails on hay doors; four-light flank windows enlarged. ASSUMPTIVE identity (71.5 m size-convergence) cap remains — verify against ranch complex before any pass.
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Stage 6 fix

Heights rescaled so total including cupola equals the stated 40 ft / 12.2 m (ridge 10.6 m, eave 6.6 m; was 14.85 m overall); cupola centred on the ridge at plan centre; wall deepened to barn-red, glazing dark with white trim (was cream), red X-braced track doors, stone-grey foundation. ASSUMPTIVE 71.5 m size-convergence identity cap remains.
`rounds/stage-6.gltf` = `candidate.gltf` (verified no-arg run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md unchanged by this round.

## Judge reviews

# Judge review — 91000989 Noble Horse Barn

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.0 features=3.5 materials=3.5 footprint=2.5 mean=3.20
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Lean-to shed roofs are stepped/gapped where they meet the central block instead of continuous dropped shed roofs each side; cupola is undersize and barely reads at ridge centre.
footprintProblem: unsure-match

Identity: ASSUMPTIVE size-convergence match at 71.5 m, 515.8 m2; nearer 120.9 m2 (31.8 m) and 312.5 m2 (52.1 m) ranch buildings rejected as too small for 75x65 ft barn. Identity plausible by proportions only, not proven - flagged.

Notes: Central gable, symmetrical lean-tos, hay/track doors and hay tracks present; white X-bracing on hay doors and flanking four-light windows weak/missing in render. Barn-red/white-trim palette in spec. Six side windows regular.

Fixes for next round: Continuous lean-to roofs, larger square gabled cupola, X-braced hay doors, verify identity against ranch complex before any pass.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.0/3.5/3.5/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Continuous lean-tos, enlarged cupola and X-braced hay doors now present, but model height 14.85 m exceeds stated 40 ft (12.2 m), cupola sits off ridge centre, and walls are beige not barn-red shiplap with white trim. ASSUMPTIVE 71.5 m size-convergence identity cap applies.
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Height rescaled to stated 40 ft, cupola centred, barn-red walls/X doors read, but assumptive 71.5 m size-convergence identity cap stands
footprintProblem: unsure-match
