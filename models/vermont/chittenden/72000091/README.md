---
nrhp_ref: '72000091'
name: Follett House
state: vermont
county: Chittenden
city: Burlington
address: 63 College St.
gers_id: 1cc22a92-023c-4566-b388-7a92a2a46604
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: brick
  palette, Ionic portico colonnade with balcony, gable dormers and four brick chimneys. Remaining: central
  cupola tiny, 5-bay west front obscured by cream portico wall/slabs, side elevations near-blank, windows
  irregular. No regression.'
lon: -73.21747375
lat: 44.4766934
eave_height_m: 7.6
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000091
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: brick
    palette, Ionic portico colonnade with balcony, gable dormers and four brick chimneys. Remaining: central
    cupola tiny, 5-bay west front obscured by cream portico wall/slabs, side elevations near-blank, windows
    irregular. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 3.5
footprint_problem: none; point-in footprint
sculpt: sculpt.py
anchor:
  lon: -73.21747375
  lat: 44.4766934
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005f6facd5e84d52c0a0d7e951023d4640d6fecef6e84d52c04a3db088063d4640278f5d58ed4d52c0dfa06241063d4640b0ff3a37ed4d52c05eba490c023d46405f6facd5e84d52c0a0d7e951023d4640
  bbox:
  - -73.2176114
  - 44.476625
  - -73.2173361
  - 44.4767619
publishable: false
---

# 72000091 — Follett House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1810 Follett House, Greek Revival brick, basement + 2.5 stories, 5-bay west front, slate gable roof, gable dormers N/S, 4 interior end chimneys, large Ionic portico colonnade + balcony, central flat-roof cupola.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 1cc22a92 score 90.0, dist 0.0m, area 304m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 41f4cf63 (16, 104m), 117a419a (11, 29m). Anchor = footprint ring vertex-mean (-73.21747375, 44.4766934), never
the NRHP point ([-73.21739837799998, 44.47666738800007]). Identity: confident.
Footprint problem: none; point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   documented west front (-u end)) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.3, 0.32, 0.36];
   eave 7.6 m, roof ridge 11.4 m, overall 12.9 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2, footprint_fit 3.5).
Largest discrepancy: Large Ionic portico colonnade with balcony and pediment becomes stacked flat slabs on stick columns along a side elevation, central cupola is a boxy stub, gable dormers tiny, four interior chimneys oversize white stacks, 5-bay front obscured, brick renders beige.

Stage-5 changes, addressing that discrepancy first: Portico moved to the documented 5-bay west front and rebuilt as a large Ionic colonnade (stouter columns, balcony slab with rail, entablature and pediment gable) instead of stacked slabs on a side elevation; central cupola rebuilt as an oblong glazed cupola with flat cap; gable dormers enlarged; four interior chimneys rebuilt smaller in brick and seated; sash widened/regularised; saturated brick palette.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (point-in footprint); footprint problem: none; point-in footprint.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 1287d4f17227147c046aee1cb36f8e42) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
