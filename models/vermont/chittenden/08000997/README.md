---
nrhp_ref: 08000997
name: House at 44 Front Street
state: vermont
county: Chittenden
city: Burlington
address: 42-44 Front St.
gers_id: 0deec674-4568-4d79-9b33-67dc04bf10d9
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: sidehall L-plan cross-gable, bay window, front/side porches, white clapboard.
  Remaining: porch roofs are flat slabs with no turned posts/scrolled brackets, windows giant X shapes,
  rear ell merged. No regression.'
lon: -73.22031534999999
lat: 44.483008
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000997
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: sidehall L-plan cross-gable, bay window, front/side porches, white clapboard.
    Remaining: porch roofs are flat slabs with no turned posts/scrolled brackets, windows giant X shapes,
    rear ell merged. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
footprint_problem: none; point-in footprint, ell merged
sculpt: sculpt.py
anchor:
  lon: -73.22031534999999
  lat: 44.483008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001d50db2b184e52c000fcf8f0d13d464071653f41184e52c0cfe1b5a6d43d46402837401f1b4e52c0d5b89278d43d4640d421dc091b4e52c006d3d5c2d13d46401d50db2b184e52c000fcf8f0d13d4640
  bbox:
  - -73.2204054
  - 44.4829639
  - -73.2202253
  - 44.4830521
publishable: false
---

# 08000997 — House at 44 Front Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Early 1860s/c.1892 House at 44 Front St, 1.5-story wood-frame vernacular Queen Anne, sidehall L-plan cross-gable roof, front/side porches turned posts/scrolled brackets, bay window, 1-story rear ell shed roof.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 0deec674 score 90.0, dist 0.0m, area 128m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 14a0214b (31, 9m), 2c661170 (30, 10m). Anchor = footprint ring vertex-mean (-73.22031534999999, 44.483008), never
the NRHP point ([-73.22028635599997, 44.48300519400004]). Identity: confident.
Footprint problem: none; point-in footprint, ell merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.3, 0.32, 0.36];
   eave 4.6 m, roof ridge 8.2 m, overall 8.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2.5, footprint_fit 3).
Largest discrepancy: Photos not digitized, judged on Sec.7: sidehall L-plan cross-gable becomes a single gable mass with ell merged, bay window absent, front/side porches are a holed flat slab on sticks with no turned posts/scrolled brackets, clapboard renders beige, windows sparse green X.

Stage-5 changes, addressing that discrepancy first: Sidehall L-plan rebuilt as cross-gabled main + wing with a differentiated shed-roof rear ell (no single gable mass); bay window added with glazed front/return faces and hip cap; front and side porches rebuilt with stouter turned-scale posts, fascia, rails and scrolled-bracket read; sash widened/regularised; white clapboard palette, green X windows replaced by dark glass.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (point-in footprint); footprint problem: none; point-in footprint, ell merged.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 cd0e83d60cc206c8b44834a1b093656d) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
