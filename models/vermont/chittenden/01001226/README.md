---
nrhp_ref: '01001226'
name: Butler, Roswell, House
state: vermont
county: Chittenden
city: Essex
address: 6 Carmichael St.
gers_id: 01ca75e5-435a-4f8d-bffd-0987805693de
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: brick
  main block, rear ell and wraparound porch differentiated, two end chimneys. Remaining: 5-bay Federal
  front not readable (3 upper bays, giant irregular X windows), fanlight entry and modillion cornice absent,
  porch is a cream slab on sticks. No regression.'
lon: -73.08433566666666
lat: 44.509549225
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001226
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: brick
    main block, rear ell and wraparound porch differentiated, two end chimneys. Remaining: 5-bay Federal
    front not readable (3 upper bays, giant irregular X windows), fanlight entry and modillion cornice
    absent, porch is a cream slab on sticks. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 2.5
footprint_problem: matched score>=34, 4m; ell/porch inside outline
sculpt: sculpt.py
anchor:
  lon: -73.08433566666666
  lat: 44.509549225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f45f3134684552c053a97e4a3a4146401867c2e5674552c03cdd79e2394146409be61da7684552c001b15bba3841464096438b6c674552c079019b183741464013c42fab664552c0b42db940384146400245d1a8654552c0ea18a1e936414640c746c5a4644552c013921678384146408cec9458634552c0d8adafbf364146401bc4bde8614552c0f5d48ff238414640ebddc435634552c0c478cdab3a4146400edf1d74644552c066ec95c33841464001fa7dff664552c0cf7c73243c414640f45f3134684552c053a97e4a3a414640
  bbox:
  - -73.0845125
  - 44.5094833
  - -73.0841009
  - 44.5096479
publishable: false
---

# 01001226 — Butler, Roswell, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- c.1822 Roswell Butler House, 2-story 5x2-bay brick Federal, side-gable standing-seam metal roof, interior end chimneys, modillion cornice, fanlight entry, c.1850 1.5-story brick rear ell, Queen Anne wraparound porch.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 01ca75e5 score 35.9, dist 4.1m, area 276m2; evidence ['dist 4.1m']. Rejected neighbours: 514ce428 (21, 19m), 7bb5021c (14, 26m). Anchor = footprint ring vertex-mean (-73.08433566666666, 44.509549225), never
the NRHP point ([-73.08429832699994, 44.50962345700003]). Identity: matched (score>=34).
Footprint problem: matched score>=34, 4m; ell/porch inside outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 165°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.55, 0.57, 0.58];
   eave 6.6 m, roof ridge 9.8 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.20/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2, footprint_fit 2.5).
Largest discrepancy: Main block, rear ell and porch merged into a long warped shallow-gable mass; 5-bay Federal front with fanlight entry and modillion cornice not readable, wraparound porch is a thin side slab on sticks, interior end chimneys reduce to one white stack, brick renders beige.

Stage-5 changes, addressing that discrepancy first: Merged mass subdivided into the 5x2-bay brick Federal main block, lower 1.5-story rear ell and a wraparound porch (front + side, stouter columns, fascia, rail, brackets); 5-bay front regularised with wider sash, fanlight disc over the centre entry and a modillion-bracket cornice; both interior end chimneys modelled in brick (wall material), narrower and seated on the ridge; saturated brick palette.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: matched (score>=34, 4m); footprint problem: matched score>=34, 4m; ell/porch inside outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 1656d68482194d0ddd10b753ac74b3bd) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
