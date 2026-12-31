---
nrhp_ref: '71000056'
name: Ethan Allen Engine company No. 4
state: vermont
county: Chittenden
city: Burlington
address: Church St.
gers_id: 893d8d6f-6d4e-46b0-bc75-51eb1fb7423f
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: red
  sandstone/brick palette and segmental-arch openings. REGRESSION vs stage 3: hip roof replaced by an
  oversize gable roof and the 85ft hose tower is buried/short with no open belfry, unlike photo 1; large
  apparatus arch is small and on a side elevation, front elevation not readable.'
lon: -73.212833375
lat: 44.4766073
eave_height_m: 11.6
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000056
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: red
    sandstone/brick palette and segmental-arch openings. REGRESSION vs stage 3: hip roof replaced by an
    oversize gable roof and the 85ft hose tower is buried/short with no open belfry, unlike photo 1; large
    apparatus arch is small and on a side elevation, front elevation not readable.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3.5
  - 3.5
footprint_problem: none; named point-in footprint
sculpt: sculpt.py
anchor:
  lon: -73.212833375
  lat: 44.4766073
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008929ecfda14d52c01e19abcdff3c46405d024b099c4d52c00c660234003d464003160a229c4d52c03ab01c21033d464066dd3f16a24d52c076e272bc023d46408929ecfda14d52c01e19abcdff3c4640
  bbox:
  - -73.213018
  - 44.4765565
  - -73.2126487
  - 44.476658
publishable: false
---

# 71000056 — Ethan Allen Engine company No. 4

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1887 Ethan Allen Engine Company No.4, Richardsonian/19th-century commercial, red sandstone + brick, 3.5 floors + basement, 85ft hose tower open belfry, Church St front, segmental-arch openings, slate/metal roof.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 893d8d6f score 115.0, dist 0.0m, area 288m2, named 'Ethan Allen Engine company No. 4'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Ethan Allen Engine company No. 4'"]. Rejected neighbours: 903df508 (34, 6m), 449cbfa8 (29, 11m). Anchor = footprint ring vertex-mean (-73.212833375, 44.4766073), never
the NRHP point ([-73.21290404799998, 44.47662117100003]). Identity: confident.
Footprint problem: none; named point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: ashlar texture, wall [0.56, 0.3, 0.24], roof [0.3, 0.32, 0.36];
   eave 11.6 m, roof ridge 14.8 m, overall 26.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 3, openings_bays 2, features 2, materials_color 2, footprint_fit 3.5).
Largest discrepancy: Hose tower and hip-roofed mass read, but 85ft tower is a plain pyramid cap with no open belfry, large arched apparatus opening and segmental-arch openings in photo 1 absent/pale slits, side elevation near-blank, red sandstone/brick renders beige.

Stage-5 changes, addressing that discrepancy first: Hose tower rebuilt to the documented 85 ft with an open paired-arch belfry stage, pyramid cap and finial (not a plain cap on a stub); large arched apparatus opening added on the front with segmental-arch openings regularised/widened on front and the previously near-blank side elevations; red sandstone/brick palette saturated, pale slits replaced by dark glass.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (named point-in footprint); footprint problem: none; named point-in footprint.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 fbcbff72dfde26560dfda8a6eaec470e) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
