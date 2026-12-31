---
nrhp_ref: 07000498
name: Mintzer House
state: vermont
county: Chittenden
city: Burlington
address: 175-177 Intervale Ave.
gers_id: ce3e345b-01b7-40d0-82aa-c876271f4ecf
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: pedimented gable-front duplex, front porch, rear wing and enclosed rear
  porch, white clapboard/slate. Remaining: 3-part stained-glass front window not readable, side windows
  are giant two-story slits, pediment detail plain. No regression.'
lon: -73.20994235
lat: 44.489048499999996
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000498
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: pedimented gable-front duplex, front porch, rear wing and enclosed rear
    porch, white clapboard/slate. Remaining: 3-part stained-glass front window not readable, side windows
    are giant two-story slits, pediment detail plain. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 3
footprint_problem: matched score>=34 in Intervale cluster, house-number order; rear porch/wing split into
  adjacent footprint, modelled front main block
sculpt: sculpt.py
anchor:
  lon: -73.20994235
  lat: 44.489048499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000fa37b316f4d52c06530eb6a973e464068a961646e4d52c0463f1a4e993e4640c1029832704d52c0047866dd9a3e464067fcb1ff704d52c0236937fa983e46400fa37b316f4d52c06530eb6a973e4640
  bbox:
  - -73.2100219
  - 44.4889959
  - -73.2098628
  - 44.4891011
publishable: false
---

# 07000498 — Mintzer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- c.1898 Mintzer House, 2-story wood-frame pedimented gable-front duplex, slate gable roof, 3-part stained-glass front window, small rear wing + 2-story enclosed hip-roof rear porch, clapboard.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen ce3e345b score 36.4, dist 3.6m, area 77m2; evidence ['dist 3.6m']. Rejected neighbours: 56f39161 (28, 12m), 6a826590 (22, 18m). Anchor = footprint ring vertex-mean (-73.20994235, 44.489048499999996), never
the NRHP point ([-73.21004063599997, 44.48908393900007]). Identity: matched (score>=34).
Footprint problem: matched score>=34 in Intervale cluster, house-number order; rear porch/wing split into adjacent footprint, modelled front main block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 149°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.3, 0.32, 0.36];
   eave 6.4 m, roof ridge 9.6 m, overall 9.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 3).
Largest discrepancy: Photos not digitized, judged on Sec.7: pedimented gable-front duplex mass reads, but pediment and 3-part stained-glass front window absent, rear wing/2-story enclosed hip porch reduce to a small slab porch, clapboard renders beige, windows black X shapes.

Stage-5 changes, addressing that discrepancy first: Pedimented gable front completed: pediment band/returns across the front and the 3-part stained-glass front window modelled (three narrow lights in the gable); rear wing and 2-story enclosed hip-roof rear porch modelled as a differentiated enclosed block with windows on both levels (not a slab); front porch given columns/hip roof; sash widened/regularised; white clapboard palette, black X windows replaced by stained-glass accent.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: matched (score>=34, Intervale cluster); footprint problem: matched score>=34 in Intervale cluster, house-number order; rear porch/wing split into adjacent footprint, modelled front main block.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 c773d06a24f7a9ce374ca3c1066d5a79) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
