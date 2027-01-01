---
nrhp_ref: '100007164'
name: Dry Pond School
state: west-virginia
county: monroe
city: Lindside
address: 4680 Pine Grove Rd.
gers_id: 40379af1-0eac-485a-acfe-d727c9017712
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.7290343090909
lat: 37.48671217272727
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007164
anchor:
  lon: -80.7290343090909
  lat: 37.48671217272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005762f94ea72e54c0339b11ef4abe424063c8fb82a72e54c06e991df34bbe4240993d1a98a62e54c0681e65694cbe42405d95fa68a72e54c03cd5c67d50be42409d7bb4dda92e54c078f3af404fbe424026be7f98a92e54c0c62066e54dbe4240736f3436aa2e54c08b08b5954dbe4240506b3fbea92e54c0daf3eb3d4bbe4240f17cab1aa92e54c0d34a21904bbe424086e05dd3a82e54c0bc3c9d2b4abe42405762f94ea72e54c0339b11ef4abe4240
  bbox:
  - -80.7291389
  - 37.4866385
  - -80.7289181
  - 37.4868314
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007164 — Dry Pond School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

SUBSTITUTE (NPS Text/Photos 1965-byte not-digitized placeholders): Wikipedia/PAWV summary labelled substitute - 1923 one-story wood-clad rural school, modest Neoclassical, recessed front entrance, hilltop. Footprint irregular 260m2 incl. possible additions; model main rectangular block + recessed entry porch, flag partial/irregular footprint.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/100007164-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 260.2m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: partial/irregular footprint; substitute evidence.
Anchor = footprint ring vertex-mean (-80.7290343090909, 37.48671217272727), never the NRHP point [-80.72903399999996, 37.48673400000007].
Footprint 260.2 m2, dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (clapboard), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.4 m. One story + gable from substitute; Overture h3.64 close to eave.
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 2.90 (3.0/3.0/2.5/3.5/2.5); largest discrepancy: recessed Neoclassical entry not readable in render (small offset gable porch at corner) and irregular 260m2 footprint reduced to inset rectangle on substitute evidence only
5. Stage-5 fix: Recessed Neoclassical entry made readable: centre bay set back 1.5 m between projecting classroom wings, wide pedimented portico in the recess (4 columns, entablature, double door, arched transom, sidelights, centred steps); lower rear addition volume differentiates the irregular footprint. Still substitute evidence only and footprint partial - held.

## Stage-5 fix (fixer did not judge)

Recessed Neoclassical entry made readable: centre bay set back 1.5 m between projecting classroom wings, wide pedimented portico in the recess (4 columns, entablature, double door, arched transom, sidelights, centred steps); lower rear addition volume differentiates the irregular footprint. Still substitute evidence only and footprint partial - held.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 100007164 Dry Pond School

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

One-story pale clapboard block and gable read, but entry/porch placement and roof triangulation do not establish the documented recessed entrance; footprint includes possible additions not modelled.

Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: recessed Neoclassical entry not readable in render (small offset gable porch at corner) and irregular 260m2 footprint reduced to inset rectangle on substitute evidence only
footprintProblem: partial
