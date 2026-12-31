---
nrhp_ref: '11000928'
name: Dumas Tenements
state: vermont
county: Chittenden
city: Winooski
address: 114 W. Allen & 114 W. Canal Sts.
gers_id: b0b665f5-223e-4520-92d2-83ef31bdab70
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: regular symmetrical window rhythm and 2-story front porch. Remaining: porch
  is warped stacked slabs not 3x1-bay hip roof, paired scrolled bracket cornice/belt course absent, only
  one of two tenements modelled, assumptive identity. No regression.'
lon: -73.191377575
lat: 44.49099995
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000928
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: regular symmetrical window rhythm and 2-story front porch. Remaining:
    porch is warped stacked slabs not 3x1-bay hip roof, paired scrolled bracket cornice/belt course absent,
    only one of two tenements modelled, assumptive identity. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2
footprint_problem: assumptive nearest 16m; modelled one tenement block, second tenement is adjacent footprint
  not modelled
sculpt: sculpt.py
anchor:
  lon: -73.191377575
  lat: 44.49099995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001682c1da3d4c52c036c24769db3e46406d31e47d414c52c084036be6da3e4640d915e934414c52c039d4efc2d63e4640b7065b913d4c52c0eb92cc45d73e46401682c1da3d4c52c036c24769db3e4640
  bbox:
  - -73.1914973
  - 44.490929
  - -73.1912578
  - 44.4910709
publishable: false
---

# 11000928 — Dumas Tenements

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Dumas Tenements, 8x4-bay 2-story flat-roof tenement, vinyl over clapboard, parapet, paired scrolled bracket cornice/belt course, symmetrical 1/1 windows, 2-story 3x1-bay hip-roof front porch, stone foundation. Photos PDF not digitized; two tenement buildings in listing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen b0b665f5 score 23.9, dist 16.1m, area 250m2; evidence ['dist 16.1m']. Rejected neighbours: 6aa3f971 (22, 18m), 189adca4 (17, 23m). Anchor = footprint ring vertex-mean (-73.191377575, 44.49099995), never
the NRHP point ([-73.19108805299999, 44.49112616000008]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 16m; modelled one tenement block, second tenement is adjacent footprint not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 6°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.92, 0.88, 0.78], roof [0.25, 0.25, 0.27];
   eave 6.8 m, roof ridge 7.6 m, overall 7.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Photos not digitized, judged on Sec.7: only one of two tenements modelled (assumptive nearest); flat-roof block reads but 8-bay symmetrical front windows cluster irregularly, 2-story 3-bay hip porch becomes a 1-story slab, paired scrolled bracket cornice/belt course faint, vinyl/clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: 8-bay symmetrical front regularised with wider 1/1 sash in even bays (no irregular clustering) and 4-bay sides; 2-story 3-bay hip-roof front porch modelled at both levels with stouter posts, fascia, rails and brackets; paired scrolled-bracket cornice and belt course bands strengthened; stone foundation band; clapboard palette lightened. Only one of the two listed tenements is modelled, retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: assumptive-nearest (weak score, flagged); footprint problem: assumptive nearest 16m; modelled one tenement block, second tenement is adjacent footprint not modelled.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 9224ae0f9565d1f25e9f7cbb350c2fac) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
