---
nrhp_ref: '73000181'
name: Stone Mill
state: vermont
county: Addison
city: Middlebury
address: Mill St.
gers_id: 93a45573-24b8-4c52-984a-574040ff7954
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Taller mill massing,
  regular side window rows, gable loading-door column and stone palette improve stage 3. Remaining: identity
  remains weak/assumptive so footprint fit cannot pass; random-ashlar stone is flat palette in render,
  loading doors are solid blue slabs, turbine-house side volumes are largely blank, and roof pitch reads
  heavier than the photo.'
lon: -73.17059900833333
lat: 44.01783821666667
eave_height_m: 6.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000181
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Taller mill massing,
    regular side window rows, gable loading-door column and stone palette improve stage 3. Remaining:
    identity remains weak/assumptive so footprint fit cannot pass; random-ashlar stone is flat palette
    in render, loading doors are solid blue slabs, turbine-house side volumes are largely blank, and roof
    pitch reads heavier than the photo.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: weak match flagged; cross footprint merges mill and turbine house
sculpt: sculpt.py
anchor:
  lon: -73.17059900833333
  lat: 44.01783821666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000cfa854e4eb4a52c0dbb7a4b448024640ce8eaf98ec4a52c0f91807f2470246403412a111ec4a52c06bee8dc64602464094347f4ceb4a52c070d9d77047024640b73b10feea4a52c047a2e1de46024640c4318111ea4a52c005f5d2b9470246406a8a5b60ea4a52c05eb06543480246403bf25190e94a52c0db13c9fc4802464064294822ea4a52c0166ef9484a024640acec16dcea4a52c0ec3603b7490246405245f12aeb4a52c00a3609394a024640c3cc881cec4a52c07b67b45549024640cfa854e4eb4a52c0dbb7a4b448024640
  bbox:
  - -73.1706907
  - 44.0177849
  - -73.1705056
  - 44.017892
publishable: false
---

# 73000181 — Stone Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Stone Mill, Middlebury: rectangular random-ashlar stone mill on Otter Creek, gable roof, brick interior chimney, vertical column of deeply inset loading doors in gable end (Sec.7).
- Combination wood/stone turbine house attached; extensive interior replacement.
- Footprint cross plan modelled as stone main block + turbine-house side volumes.

## Match decision

assumptive (nearest footprint 26.7m on Mill St, stone mill plan/size converge; score 13.3 weak reassessed). Chosen 93a45573-24b8-4c52-984a-574040ff7954 score 13.3, dist 26.7m,
area 101.1m2, Overture height 5.8, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.17059900833333, 44.01783821666667), never the NRHP point [-73.17040145899995, 44.01810993300006].
Footprint problem: weak match flagged; cross footprint merges mill and turbine house.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.4m from mill stories/photos; Overture height 5.8m ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5,
openings_bays 2, features 2.5, materials_color 2,
footprint_fit 2.5). Largest discrepancy: Weak assumptive match flagged: four-story random-ashlar stone mill renders smooth beige and too low, side fenestration is largely blank versus the photo's regular window grid, gable loading-door column reads but with X-pattern doors, and turbine house is a blank box.

Stage-5 changes, addressing that discrepancy first: Weak assumptive identity retained/flagged. Mill raised to four-story read (eave 9.0 m) with three regular side window rows; random-ashlar stone texture/palette; gable loading-door column extended to four deeply-trimmed doors; turbine houses given shed roofs, windows and door instead of blank slabs; brick chimney smaller.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: assumptive (nearest footprint 26.7m on Mill St, stone mill plan/size converge; score 13.3 weak reassessed); footprint problem: weak match flagged; cross footprint merges mill and turbine house.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 f02c75eeb22c8b8a2e31d439894453c4) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
