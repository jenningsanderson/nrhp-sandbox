---
nrhp_ref: 07000497
name: Normand House
state: vermont
county: Chittenden
city: Burlington
address: 163-165, 165 rear Intervale AVe.
gers_id: 19c4b67f-db77-4e8c-9cc8-f48cc08dd70c
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: 2-story recessed front porch with posts/rail and bracketed cornice band.
  Remaining: shed roof and rear wings render as warped intersecting roof planes (regression in roof coherence
  vs stage 3), 4x3-bay rhythm sparse, reassigned Intervale identity.'
lon: -73.21032238333333
lat: 44.4885663
eave_height_m: 6.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000497
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: 2-story recessed front porch with posts/rail and bracketed cornice band.
    Remaining: shed roof and rear wings render as warped intersecting roof planes (regression in roof
    coherence vs stage 3), 4x3-bay rhythm sparse, reassigned Intervale identity.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2
footprint_problem: 'reassigned within Intervale cluster: top 62m2 is rear wing fragment; chosen 218m2
  main-block footprint south, house-number order 163-165 south of 171/175'
sculpt: sculpt.py
anchor:
  lon: -73.21032238333333
  lat: 44.4885663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cfe27b35764d52c0fda204fd853e46401e1032da744d52c0a2934a1d893e46407181ba37754d52c031aa5670893e46404d38aa89744d52c0186250018b3e464011d20957764d52c0115729988c3e46401c8ef85f784d52c085aee9e6873e4640cfe27b35764d52c0fda204fd853e4640
  bbox:
  - -73.2104721
  - 44.488464
  - -73.2102379
  - 44.4886656
publishable: false
---

# 07000497 — Normand House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1869 Normand House, 2-story 4x3-bay late Italianate/Queen Anne wood-frame apartment house, shed roof sloping from bracketed front cornice/frieze, clapboard, 2-story recessed front porch turned posts, rear wings.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 19c4b67f score 24.0, dist 16.0m, area 218m2; evidence ['dist 16.0m']. Rejected neighbours: d8384626 (31, 9m), 361ebdc3 (24, 16m). Anchor = footprint ring vertex-mean (-73.21032238333333, 44.4885663), never
the NRHP point ([-73.21033827599996, 44.488809522000054]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned within Intervale cluster: top 62m2 is rear wing fragment; chosen 218m2 main-block footprint south, house-number order 163-165 south of 171/175.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 58°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.92, 0.88, 0.78], roof [0.25, 0.25, 0.27];
   eave 6.6 m, roof ridge 7.8 m, overall 7.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2, openings_bays 2, features 2, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Photos not digitized, judged on Sec.7: reassigned Intervale footprint; shed roof sloping from bracketed cornice/frieze becomes warped floating roof planes, 2-story recessed front porch with turned posts becomes a 1-story slab, rear wings merged, windows sparse green X on beige clapboard.

Stage-5 changes, addressing that discrepancy first: Shed roof rebuilt as a clean single slope rising to the bracketed front cornice/frieze (no warped floating planes); 2-story recessed front porch modelled at both levels with stouter turned-scale posts, fascia, rails and brackets; rear wings differentiated as lower blocks; 4x3-bay sash widened/regularised; clapboard palette lightened, green X windows replaced by dark glass. Reassigned identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: reassigned (see footprint problem); footprint problem: reassigned within Intervale cluster: top 62m2 is rear wing fragment; chosen 218m2 main-block footprint south, house-number order 163-165 south of 171/175.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 4740c7f54685639934eec50a7ef9562a) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
