---
nrhp_ref: 08000033
name: Gardnerville Elementary School
state: nevada
county: douglas
city: Gardnerville
address: 1290 Toler Ave.
gers_id: 12951393-ef9c-495b-8c57-85b18e30f429
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.74306145333334
lat: 38.94038516
eave_height_m: 5.0
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000033
anchor:
  lon: -119.74306145333334
  lat: 38.94038516
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000bbe4c97f92ef5dc00b314dc7527843402c2ae27492ef5dc0fe2b2b4d4a784340c6585cd287ef5dc0aa5be26d4a784340329985d187ef5dc0e0fe12a749784340da73999a84ef5dc01cbb9fae497843400f4240be84ef5dc01b3a2cc36e784340aa09473591ef5dc0c108d0a56e7843400929893691ef5dc0c7d9740470784340b463d98294ef5dc020ddbefd6f784340c084c08094ef5dc0e083d72e6d784340f4a5b73f97ef5dc06306cf296d7843400ce8853b97ef5dc0ad9c627a67784340372273c089ef5dc0cb1132906778434013a8b4b489ef5dc09f888f995578434048872c778bef5dc029a61cdd52784340bbe4c97f92ef5dc00b314dc752784340
  bbox:
  - -119.7436065
  - 38.9397477
  - -119.7424685
  - 38.9409185
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000033 — Gardnerville Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1928 Neoclassical U-shaped 1-story+basement red-brick elementary, concrete foundation raised 2.5ft, 6/6 sash brick lintels, front portico gabled pediment circular vent on 4 Doric columns, fanlight double doors, entablature/frieze/cornice, low-pitch red sheet-metal roof (description in 08000034 PDF; NPS continuation sheets cross-swapped). Modern campus buildings not modelled.

## Match decision

score 77.1 name-sim 0.87 polygon-overlap 0.85 BUT merged campus footprint 6448m2; historic U modelled at N portion near NRHP point, footprint fit low. Chosen 12951393-ef9c-495b-8c57-85b18e30f429 v2, 6448.4 m2, dist
10.1 m, score 77.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence
['dist 10.1m', 'polygon-overlap 0.85 of footprint', "name-sim 0.87 'Gardnerville Elementary'"]. Anchor = footprint ring vertex-mean (-119.74306145333334, 38.94038516),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 38.0x24.0 m
   (frame u at 90 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 4 side bays,
   1 story, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: portico4, steps, band, arch; sign lettering not modelled.

Heights: eave 5.0 m, total 6.2 m (text/photos;
Overture height 3.9188716411590576). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: gabled pediment portico with circular vent, 4 Doric columns+capitals, entablature, fanlight double doors, tall 6/6 sash (arch grid removed), raised basement+windows, roof toned/lowered; merged-campus footprint problem + unverified anchor retained and flagged. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 08000033 Gardnerville Elementary School

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 1.5 (mean 2.30)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Merged 6,448 m2 campus footprint: historic U is placed within it but footprint fit is inherently low; portico with pediment/circular vent/4 Doric columns does not read and red roof dominates.

Fixes for next round:
- Footprint problem: seek split/historic-only footprint or record placement uncertainty prominently; anchor is not verified
- Front portico: gabled pediment, circular vent, 4 Doric columns, fanlight double doors, entablature/cornice
- 6/6 sash with brick lintels, raised basement; low-pitch red metal roof tone/pitch from photo

Stage-5 fix applied (sculptor, not a re-judge): gabled pediment portico with circular vent, 4 Doric columns+capitals, entablature, fanlight double doors, tall 6/6 sash (arch grid removed), raised basement+windows, roof toned/lowered; merged-campus footprint problem + unverified anchor retained and flagged. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 3.0, openings/bays 2.5, features 3.0, materials/color 3.0, footprint fit 1.5 (mean 2.60)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: U-plan improved but red roof still dominates, portico/Doric columns are not legible in render, and merged 6,448 m2 campus footprint with unverified anchor remains the controlling problem.
