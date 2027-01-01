---
nrhp_ref: '84003634'
name: Estill, Wallace, Sr., House
state: west-virginia
county: monroe
city: Union
address: WV 122
gers_id: 80f25093-016e-46ca-a371-f841570a7a47
overture_version: 4
status: finished
held_reason: null
lon: -80.62838047142857
lat: 37.52627594285714
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003634
anchor:
  lon: -80.62838047142857
  lat: 37.52627594285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001a16a3ae352854c024b0de4d5cc34240c670d0b9362854c0fe3d1d3460c342409c470f8d382854c0f99a8af95ec342408436efee372854c04281d2ab5cc34240ef8a85c6382854c0ad09b31a5cc342405a417859382854c08a952c825ac342401a16a3ae352854c024b0de4d5cc34240
  bbox:
  - -80.6284653
  - 37.5261996
  - -80.6282765
  - 37.5263734
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003634 — Estill, Wallace, Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

Section7+photo: 1773 stone block 20.5x25.5ft + frame addition total 20.5x48ft front, 5-bay (3 stone+2 clapboard), medium gable raised-seam metal, exterior stone end chimneys, gable attic windows, 1-story rear ell 16x24ft, three porches, front porch c.1915 classical columns. Footprint 181m2; model stone+frame as one mass with stone texture note (single wall mat limitation), rear ell, front porch.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/84003634-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 38.6, dist 1.4m, area 181.5m2, name None, evidence ['dist 1.4m']; flag: stone+frame single-material limitation.
Anchor = footprint ring vertex-mean (-80.62838047142857, 37.52627594285714), never the NRHP point [-80.62847815899994, 37.52624827100004].
Footprint 181.5 m2, dist 1.4 m, score 38.6, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (stone), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.6 m. 2 stories + medium gable; photo proportion.
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 3.30 (3.5/3.5/3.5/2.5/3.5); largest discrepancy: frame/clapboard half of 5-bay front rendered in same stone as 1773 stone block, erasing the documented two-material composition
5. Stage-5 fix: Two-material composition restored: 1773 stone block (3 bays, stone texture) vs frame/clapboard addition (2 bays, pale material + clapboard shadow lines, material-break pilaster, frame rear ell); massive exterior stone end chimneys rebuilt from the ground; attic gable windows; classical porch columns with capitals + entablature.

## Stage-5 fix (fixer did not judge)

Two-material composition restored: 1773 stone block (3 bays, stone texture) vs frame/clapboard addition (2 bays, pale material + clapboard shadow lines, material-break pilaster, frame rear ell); massive exterior stone end chimneys rebuilt from the ground; attic gable windows; classical porch columns with capitals + entablature.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 84003634 Estill, Wallace, Sr., House

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Two-story gabled mass, exterior end chimneys, rear ell and classical-column front porch read; footprint fit good, material split fails.

Final scores: 3.5/3.5/3.5/2.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: frame/clapboard half of 5-bay front rendered in same stone as 1773 stone block, erasing the documented two-material composition
footprintProblem: none
