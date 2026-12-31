---
nrhp_ref: '12000293'
name: Fitzgerald, William, Block
state: vermont
county: Chittenden
city: Burlington
address: 57-63 N. Champlain St.
gers_id: fc70eabb-b4df-48cd-b693-0eb3fb9835ce
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: SE storefront with display windows and differentiated brick north wall.
  Remaining: windows/doors are giant brown irregular X shapes, parapet paired brackets/drop spindles absent,
  transom not readable, split footprint front fragment only. No regression.'
lon: -73.21745053333333
lat: 44.48426213333334
eave_height_m: 7.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000293
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: SE storefront with display windows and differentiated brick north wall.
    Remaining: windows/doors are giant brown irregular X shapes, parapet paired brackets/drop spindles
    absent, transom not readable, split footprint front fragment only. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 2
footprint_problem: matched score>=34 but footprint split into fc70+894d fragments; modelled front fragment
  mass, full block extends into adjacent fragment
sculpt: sculpt.py
anchor:
  lon: -73.21745053333333
  lat: 44.48426213333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009faeee58ec4d52c0c0023d79fd3d46409f97e546ec4d52c0c7551b52fb3d464035d3bd4eea4d52c00845a973fb3d46401d91ef52ea4d52c0c10875ecfb3d4640be5d4079e94d52c0a3c1b7fafb3d4640d6b61787e94d52c0e3aa0da9fd3d46409faeee58ec4d52c0c0023d79fd3d4640
  bbox:
  - -73.2175505
  - 44.4842322
  - -73.2173751
  - 44.4843036
publishable: false
---

# 12000293 — Fitzgerald, William, Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- William Fitzgerald Block, 6x4-bay flat-roof 2-story wood-frame commercial/residential block, clapboard, parapet paired brackets/drop spindles, storefront SE corner with transom/display windows, brick north wall. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen fc70eabb score 37.4, dist 2.6m, area 94m2; evidence ['dist 2.6m']. Rejected neighbours: 894d862f (36, 4m), 29b469b9 (31, 9m). Anchor = footprint ring vertex-mean (-73.21745053333333, 44.48426213333334), never
the NRHP point ([-73.21734376099994, 44.48424669500008]). Identity: matched (score>=34).
Footprint problem: matched score>=34 but footprint split into fc70+894d fragments; modelled front fragment mass, full block extends into adjacent fragment.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.92, 0.88, 0.78], roof [0.25, 0.25, 0.27];
   eave 7.0 m, roof ridge 7.8 m, overall 7.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.20/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Photos not digitized, judged on Sec.7: split footprint, front fragment only; flat-roof block reads but SE storefront with transom/display windows absent (red X doors), parapet paired brackets/drop spindles absent, brick north wall not differentiated, clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: SE storefront modelled with large display windows, transom band and recessed entrance (red X doors removed); parapet paired brackets and drop spindles added; brick north wall differentiated with a muted brick-accent panel; 6x4-bay sash widened/regularised; clapboard palette lightened. Split-footprint identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: matched (score>=34, split footprint); footprint problem: matched score>=34 but footprint split into fc70+894d fragments; modelled front fragment mass, full block extends into adjacent fragment.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 98b0355102c74623230eba495c232f1c) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
