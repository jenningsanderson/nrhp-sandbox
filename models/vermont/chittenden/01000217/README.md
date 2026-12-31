---
nrhp_ref: '01000217'
name: First Baptist Church
state: vermont
county: Chittenden
city: Burlington
address: 81 St. Paul St.
gers_id: 350c3d3d-e254-40ad-9a53-d4e8d1ebfb15
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Fix lands: brick
  palette, gabled main block differentiated from north addition, and tall green-patina steeple. Remaining:
  open belfry stages absent (tiny slits on a cone), projecting entry tower/front facade not readable,
  arched windows sparse, belt course/buttresses/stone lintels absent, merged reassigned footprint. No
  regression.'
lon: -73.22265915
lat: 44.484359875
eave_height_m: 8.2
total_height_m: 33.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000217
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Fix lands: brick
    palette, gabled main block differentiated from north addition, and tall green-patina steeple. Remaining:
    open belfry stages absent (tiny slits on a cone), projecting entry tower/front facade not readable,
    arched windows sparse, belt course/buttresses/stone lintels absent, merged reassigned footprint. No
    regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 2
footprint_problem: 'reassigned by size/form: top candidates are 101/86m2 fragments; chosen 781m2 brick
  church footprint 18m from point, main block+addition merged'
sculpt: sculpt.py
anchor:
  lon: -73.22265915
  lat: 44.484359875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ddc94c0e444e52c02f6af7ab003e464014e97e4e414e52c0c28476f3f93d4640ffe9060a3c4e52c0a8d4db55fe3d4640c8cad4c93e4e52c0aa79330f053e4640ddc94c0e444e52c02f6af7ab003e4640
  bbox:
  - -73.2229038
  - 44.4841904
  - -73.2224145
  - 44.4845294
publishable: false
---

# 01000217 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- First Baptist Church, brick Italianate/Romanesque, 2-story 6-bay main block, projecting entry tower with 110ft copper steeple (green patina), stone lintels, brick belt course/buttresses, slate gable roof, 1984 3-story north addition, arched windows.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 350c3d3d score 21.9, dist 18.1m, area 781m2; evidence ['dist 18.1m']. Rejected neighbours: c0509c60 (29, 11m), aad94a8b (27, 13m). Anchor = footprint ring vertex-mean (-73.22265915, 44.484359875), never
the NRHP point ([-73.22295565499996, 44.484136043000035]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned by size/form: top candidates are 101/86m2 fragments; chosen 781m2 brick church footprint 18m from point, main block+addition merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 30°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.3, 0.32, 0.36];
   eave 8.2 m, roof ridge 12.4 m, overall 33.5 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 2, materials_color 2, footprint_fit 2).
Largest discrepancy: Reassigned merged main+addition footprint extruded as a 39x38m hip-roofed mass instead of gabled brick church; 110ft copper steeple becomes a plain dark cone on a stub with no open belfry stages/patina, arched windows are sparse pale slits, brick renders beige, belt course/buttresses/stone lintels absent.

Stage-5 changes, addressing that discrepancy first: Merged footprint subdivided: gabled brick main church (not a hip-roofed slab) with a differentiated 3-story north addition and lower south wing; entry tower rebuilt with an open paired-arch belfry stage and a tall copper-patina (accent) octagonal steeple to the documented 110 ft; six tall arched side windows widened/full-height with stone-trim surrounds; brick buttresses between bays, belt course and cornice bands added; saturated brick palette, pale-slit windows replaced by patina/stained accent.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: reassigned (see footprint problem); footprint problem: reassigned by size/form: top candidates are 101/86m2 fragments; chosen 781m2 brick church footprint 18m from point, main block+addition merged.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 9a514785cd03adfdc374e68770f6a9df) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
