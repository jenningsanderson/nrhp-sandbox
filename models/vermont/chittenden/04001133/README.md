---
nrhp_ref: '04001133'
name: Burlington Traction Company
state: vermont
county: Chittenden
city: Burlington
address: 662 Riverside Ave., includes 321-343 N. Winooski Ave.
gers_id: 1882e56b-a3a2-4cee-94e1-d27b591f37fc
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Fix lands: brick
  palette, four garage bays and segmental-arch window rhythm. Remaining: still a 66m-long slab vs documented
  c.132x100ft main block, rear additions indistinguishable, corbeled cornice/brick piers faint, windows
  clustered at ends, reassigned footprint. No regression.'
lon: -73.206018675
lat: 44.49083
eave_height_m: 5.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001133
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Fix lands: brick
    palette, four garage bays and segmental-arch window rhythm. Remaining: still a 66m-long slab vs documented
    c.132x100ft main block, rear additions indistinguishable, corbeled cornice/brick piers faint, windows
    clustered at ends, reassigned footprint. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3.5
  - 2
footprint_problem: 'reassigned by exact dimensions: NRHP point offset, candidates 170m+ south are neighbours;
  chosen 1257m2 footprint = 132x100ft main block, additions merged/separate'
sculpt: sculpt.py
anchor:
  lon: -73.206018675
  lat: 44.49083
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d80c7041364d52c05f7afb73d13e4640fd5877e2284d52c01fbfb7e9cf3e4640d982948e284d52c0ec6af294d53e4640d39453f1354d52c02d26361fd73e4640d80c7041364d52c05f7afb73d13e4640
  bbox:
  - -73.2064365
  - 44.49072
  - -73.2056004
  - 44.49094
publishable: false
---

# 04001133 — Burlington Traction Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Burlington Traction Co. Upper Car Barn, 1-story flat-roof brick trolley/bus barn, main block c.132x100ft 4 garage bays, corbeled cornice/brick piers, segmental-arch 6/6 windows, c.1905/1910 rear additions; Lower Car Barn separate.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 1882e56b score 0.0, dist 0.0m, area 1257m2; evidence ['reassigned by exact dimensions: NRHP point offset, candidates 170m+ south are neighbours; chosen 1257m2 footprint = 132x100ft main block, additions merged/separate']. Rejected neighbours: ab5227c5 (0, 270m), 51457485 (0, 216m), 6af2e836 (0, 173m). Anchor = footprint ring vertex-mean (-73.206018675, 44.49083), never
the NRHP point ([-73.20580877099997, 44.49134023100004]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned by exact dimensions: NRHP point offset, candidates 170m+ south are neighbours; chosen 1257m2 footprint = 132x100ft main block, additions merged/separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 175°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.25, 0.25, 0.27];
   eave 5.8 m, roof ridge 6.6 m, overall 6.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 1.80/5** (massing_roof 2, openings_bays 1.5, features 1.5, materials_color 2, footprint_fit 2).
Largest discrepancy: Reassigned footprint modelled as a 67x25m flat slab versus documented c.132x100ft (40x30m) main block; four garage bays absent, segmental-arch 6/6 windows are pale slits clustered at the ends, corbeled cornice/brick piers absent, brick renders beige, rear additions indistinguishable.

Stage-5 changes, addressing that discrepancy first: Footprint subdivided into the documented c.40 m main car-barn block and differentiated lower rear additions (no 67 m slab; spurious stacked loading doors/hoisting boom removed); four large garage bays added on the front between brick piers; segmental-arch windows widened/tall on front and sides; corbeled cornice bands added; saturated brick palette, pale slits replaced by dark glass. Footprint depth still short of the documented 100 ft, retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: reassigned (see footprint problem); footprint problem: reassigned by exact dimensions: NRHP point offset, candidates 170m+ south are neighbours; chosen 1257m2 footprint = 132x100ft main block, additions merged/separate.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 745ac685e5454e1fedcd2ff0d425f51c) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
