---
nrhp_ref: 01001238
name: Saltus Grocery Store
state: vermont
county: Chittenden
city: Burlington
address: 299-301 N. Winooski Ave.
gers_id: 336ca6d8-8699-4d2c-aa65-fb467c0e1472
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: truncated
  triangular corner plan, storefront windows/recessed entrance and bracketed cornice band now read. Remaining:
  model oversize vs documented c.24x24x29ft plan, upper 3-bay windows irregular, rear addition merged
  into same box. No regression.'
lon: -73.20787922
lat: 44.4881504
eave_height_m: 6.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001238
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: truncated
    triangular corner plan, storefront windows/recessed entrance and bracketed cornice band now read.
    Remaining: model oversize vs documented c.24x24x29ft plan, upper 3-bay windows irregular, rear addition
    merged into same box. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: named footprint 29m from point (point in street); triangular plan approximated in rectangular
  frame bounds
sculpt: sculpt.py
anchor:
  lon: -73.20787922
  lat: 44.4881504
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000bad16cc34d4d52c07853db977d3e464001367bfb4e4d52c078f7b64f7d3e464002953b7d4e4d52c02d8084bc793e464032337dc04d4d52c0f1f109d9793e4640d375977a4c4d52c0b515a0127c3e4640bad16cc34d4d52c07853db977d3e4640
  bbox:
  - -73.2079457
  - 44.4880901
  - -73.2077929
  - 44.4882078
publishable: false
---

# 01001238 — Saltus Grocery Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1897 Saltus Grocery Store, 2-story flat-roof wood-frame clapboard corner store, truncated triangular plan c.24x24x29ft, 3-bay sides, bracketed cornice, storefront windows/recessed entrance, 2-story rear addition.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 336ca6d8 score 35.8, dist 29.2m, area 99m2, named 'Saltus Grocery Store'; evidence ["name-sim 1.00 'Saltus Grocery Store'"]. Rejected neighbours: 4dae9657 (34, 6m), 666ebcf3 (29, 11m). Anchor = footprint ring vertex-mean (-73.20787922, 44.4881504), never
the NRHP point ([-73.20748633099998, 44.48830569100005]). Identity: confident.
Footprint problem: named footprint 29m from point (point in street); triangular plan approximated in rectangular frame bounds.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 101°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.92, 0.88, 0.78], roof [0.25, 0.25, 0.27];
   eave 6.8 m, roof ridge 7.5 m, overall 6.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: Truncated triangular corner-store plan approximated as a plain rectangular flat-roof box; storefront windows/recessed entrance and bracketed cornice absent/faint, 3-bay sides collapse to red X windows clustered at one corner, rear addition merged invisibly.

Stage-5 changes, addressing that discrepancy first: Truncated triangular plan modelled as the actual footprint prism (not a rectangular box) with flat roof and bracketed cornice; storefront added on the street faces (large display windows, transom band, recessed centre entrance with steps); upper 3-bay sides regularised with wider sash; 2-story rear addition differentiated as a lower block; clapboard palette lightened, red X windows replaced by dark glass.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (named footprint 29m from point); footprint problem: named footprint 29m from point (point in street); triangular plan approximated in rectangular frame bounds.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 6a7ad3f55d69fc0d255bdf328b282e23) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
