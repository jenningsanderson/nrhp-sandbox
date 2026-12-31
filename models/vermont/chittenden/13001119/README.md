---
nrhp_ref: '13001119'
name: Apartment Building at 27 and 31 Peru Street and 29 Johnson Street
state: vermont
county: Chittenden
city: Burlington
address: 27 & 31 Peru & 29 Johnson Sts.
gers_id: ad9bddb7-ad87-4912-b094-f244d3634f54
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: cross-gable east, front and rear porches, center chimney and redstone foundation
  band. Remaining: windows clustered with blank elevations, scalloped slate bands absent, split footprint
  main block only. No regression.'
lon: -73.2157838
lat: 44.48443196666667
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001119
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: cross-gable east, front and rear porches, center chimney and redstone
    foundation band. Remaining: windows clustered with blank elevations, scalloped slate bands absent,
    split footprint main block only. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: point-in but footprint split with adjacent fragment; modelled main front block
sculpt: sculpt.py
anchor:
  lon: -73.2157838
  lat: 44.48443196666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cb75093dd14d52c0a59421d8023e46407d7c9d2fd14d52c0b2bedc82003e4640ccaf8b47ce4d52c0f4ad6aa4003e46409c2bef4fce4d52c0e76f4221023e4640aedbfbafce4d52c0ffb1101d023e46402b5904b5ce4d52c0fec57df5023e4640cb75093dd14d52c0a59421d8023e4640
  bbox:
  - -73.2158959
  - 44.4843906
  - -73.2157153
  - 44.4844653
publishable: false
---

# 13001119 — Apartment Building at 27 and 31 Peru Street and 29 Johnson Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Apartment Building 27/31 Peru + 29 Johnson, 3x6-bay 2.5-story gable-roof wood frame, clapboard, slate scalloped bands, cross-gable east, center ridge chimney, redstone foundation, front/rear porches. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen ad9bddb7 score 90.0, dist 0.0m, area 106m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: a2a918be (36, 4m), dae605dc (30, 10m). Anchor = footprint ring vertex-mean (-73.2157838, 44.48443196666667), never
the NRHP point ([-73.21586802499996, 44.48444869300005]). Identity: confident.
Footprint problem: point-in but footprint split with adjacent fragment; modelled main front block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 2°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.92, 0.88, 0.78], roof [0.3, 0.32, 0.36];
   eave 6.8 m, roof ridge 10.4 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: Photos not digitized, judged on Sec.7: split footprint, main front block only; cross-gable east absent, front/rear porches reduce to one flat slab, windows red X clustered on the front with blank sides, center chimney oversize, clapboard renders beige, scalloped slate bands absent.

Stage-5 changes, addressing that discrepancy first: Cross-gable east modelled as a differentiated front block with its own gable roof; front and rear porches both modelled with columns/fascia/rails; windows redistributed evenly (3-bay front, 6-bay sides, no blank sides or front clustering) and widened; centre chimney rebuilt narrower/seated; scalloped slate bands read as trim strips on the cross gable; clapboard palette lightened, red X windows replaced by dark glass. Split-footprint identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (point-in, split footprint); footprint problem: point-in but footprint split with adjacent fragment; modelled main front block.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 7590f47c1a2ec8cf4d1270f99a86dedc) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
