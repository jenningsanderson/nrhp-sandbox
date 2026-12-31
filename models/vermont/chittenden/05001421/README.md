---
nrhp_ref: '05001421'
name: Ruggles, Lucy, House
state: vermont
county: Chittenden
city: Burlington
address: 262 S. Prospect St.
gers_id: e7f6cab9-e39e-43ab-861e-b3244b14fe23
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: bellcast Mansard tower, brick main block vs weatherboard addition, bracket
  cornice band. Remaining: tower cap oversize/pointy, paired brackets/splayed lintels not readable, ell/additions
  merged, windows irregular X, assumptive ''Clement House'' identity. No regression.'
lon: -73.20013487727273
lat: 44.47497853181818
eave_height_m: 7.4
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001421
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: bellcast Mansard tower, brick main block vs weatherboard addition, bracket
    cornice band. Remaining: tower cap oversize/pointy, paired brackets/splayed lintels not readable,
    ell/additions merged, windows irregular X, assumptive ''Clement House'' identity. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2
footprint_problem: assumptive nearest named 'Clement House' 24m; merged main+tower+ells/additions in outline
sculpt: sculpt.py
anchor:
  lon: -73.20013487727273
  lat: 44.47497853181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000ad7603bbd04c52c0c286a757ca3c464030f9fab5d04c52c0990d32c9c83c4640ad48f196d04c52c02ecd08cac83c4640ef096d94d04c52c0b76e9406c83c46405b9b21b0cd4c52c017a5df19c83c46402c1785b8cd4c52c05dd5a3baca3c4640a84cd64dce4c52c0751772b6ca3c46404f498c54ce4c52c07fd360bfcc3c4640c11e1329cd4c52c0504fc4c7cc3c4640c11e1329cd4c52c07f0173e3cc3c464026d016c6cc4c52c03e40f7e5cc3c4640cdcccccccc4c52c0a22d420ccf3c4640c11e1329cd4c52c0e3eebd09cf3c46408b7e7e29cd4c52c05562e822cf3c46407e4056a6ce4c52c05b67d718cf3c4640ea807fa5ce4c52c0010869d7ce3c46400db0ea07d04c52c0070d58cdce3c4640fb720b02d04c52c06df2a501cd3c46407df266c3d04c52c0f0749dfccc3c4640cbd4c9bed04c52c0a4af7b86cb3c464048f31142d14c52c050b12083cb3c46402a954b3ed14c52c06f884c54ca3c4640ad7603bbd04c52c0c286a757ca3c4640
  bbox:
  - -73.2002721
  - 44.4748543
  - -73.1999984
  - 44.4750713
publishable: false
---

# 05001421 — Ruggles, Lucy, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1857 Lucy Ruggles House, 2.5-story 3x2-bay brick Italianate eaves-front main block, 3.5-story bellcast Mansard tower, paired bracket cornice, splayed brick lintels, 3-story center ell + new rear/north additions differentiated weatherboard.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen e7f6cab9 score 28.8, dist 24.1m, area 342m2, named 'Clement House'; evidence ['dist 24.1m', "name-sim 0.52 'Clement House'"]. Rejected neighbours: 8b4f97ce (19, 21m), 9713cd49 (15, 246m). Anchor = footprint ring vertex-mean (-73.20013487727273, 44.47497853181818), never
the NRHP point ([-73.19969535799999, 44.47501247200006]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest named 'Clement House' 24m; merged main+tower+ells/additions in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 91°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.25, 0.25, 0.27];
   eave 7.4 m, roof ridge 10.6 m, overall 14.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 2, materials_color 2, footprint_fit 2).
Largest discrepancy: Photos not digitized, judged on Sec.7: assumptive 'Clement House' footprint merges main block, tower, ells and additions into one mass under an oversize black roof; 3.5-story bellcast Mansard tower is a squat pyramid stub, paired bracket cornice and splayed lintels absent, brick renders beige with sparse white slit windows.

Stage-5 changes, addressing that discrepancy first: Merged outline subdivided into the brick eaves-front main block, centre ell and differentiated weatherboard (trim) rear/north additions under separate roofs (no oversize single roof); tower rebuilt as a tall 3.5-story bellcast Mansard tower (two-stage flared cap + finial, paired arches); paired bracket cornice and splayed-lintel trim over front windows added; sash widened/regularised; saturated brick palette. Assumptive identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: assumptive-nearest (weak score, flagged); footprint problem: assumptive nearest named 'Clement House' 24m; merged main+tower+ells/additions in outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 702b4d590fb02328e3891d3222a381d4) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
