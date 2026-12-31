---
nrhp_ref: '01000212'
name: Salisbury Congregational Church
state: vermont
county: Addison
city: Salisbury
address: West Salisbury Rd.
gers_id: eaaf1d14-787b-4644-8f6f-86dbd1b45192
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tall four-stage
  tower, massive front windows flanking centre door, three paired side windows and rear vestibule now
  match photo/Sec.7. Remaining: steeple is a smooth cone rather than octagonal tin-shingle, circular-panel
  stage carries a solid green disc, sash+green shutters merge into green slabs, and merged footprint includes
  rear vestibule. No regression.'
lon: -73.10232221363637
lat: 43.897195818181814
eave_height_m: 5.4
total_height_m: 18.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000212
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tall four-stage
    tower, massive front windows flanking centre door, three paired side windows and rear vestibule now
    match photo/Sec.7. Remaining: steeple is a smooth cone rather than octagonal tin-shingle, circular-panel
    stage carries a solid green disc, sash+green shutters merge into green slabs, and merged footprint
    includes rear vestibule. No regression.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3
footprint_problem: merged footprint includes rear vestibule bump, modelled as second block
sculpt: sculpt.py
anchor:
  lon: -73.10232221363637
  lat: 43.897195818181814
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000949169238d4652c0dbf1cb05d3f2454094d920938c4652c0bdec8d10d4f2454041dbc58f8c4652c064e94317d4f2454053ea92718c4652c0580d784fd4f24540a6a3d23e8c4652c075de6badd4f24540c47762d68b4652c0c2bd326fd5f245402a858abb8b4652c010e5b0a0d5f24540b9b53b5a8b4652c00fcb0b55d6f2454071c1be428b4652c0e0748181d6f24540adf314de8a4652c0f197bb3bd7f24540959a3dd08a4652c0620be654d7f24540a18d12aa8a4652c0cda7339cd7f245401d4afe718c4652c0a3ac8493d9f24540fae648788c4652c049a93a9ad9f24540352d0cec8c4652c0a869bc19daf245402f281df68c4652c0cce37a25daf24540231e3f0a8d4652c0ea584a3bdaf245407c3892158d4652c0cce37a25daf245400bf379208d4652c0d8ed5811daf245408299a5538d4652c0919db7b1d9f2454017878e788d4652c0e43fee6cd9f245402e64647f8f4652c0f8a2e2a4d5f24540949169238d4652c0dbf1cb05d3f24540
  bbox:
  - -73.1025084
  - 43.8970649
  - -73.1022134
  - 43.8972849
publishable: false
---

# 01000212 — Salisbury Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- 1842 Greek Revival meeting house 42x57ft, white clapboard, slate gable roof, 4ft limestone foundation, pedimented gables, corner pilasters (Sec.7).
- 3-bay front, centre double door with trabeated surround, massive 30/30 windows 8x4ft with green louvered shutters; sides three paired 2/2 windows.
- Four-stage tapered bell tower over front doors: pedestal, chamfered base with circular panels, belfry with green louvers, octagonal tin-shingle steeple doubling height; rear vestibule and brick chimney.

## Match decision

confident (named Salisbury Congregational Church, score 58.4, 6.6m). Chosen eaaf1d14-787b-4644-8f6f-86dbd1b45192 score 58.4, dist 6.6m,
area 288.0m2, Overture height 9.3, name 'Salisbury Congregational Church',
evidence ['dist 6.6m', "name-sim 1.00 'Salisbury Congregational Church'"]. Anchor = footprint ring vertex-mean
(-73.10232221363637, 43.897195818181814), never the NRHP point [-73.10222964299999, 43.89709250100003].
Footprint problem: merged footprint includes rear vestibule bump, modelled as second block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.4m/ridge 8.8m/steeple 16.0m (tower doubles height, Sec.7); Overture height 9.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Four-stage tower is far too short/squat versus the tall octagonal tin steeple doubling the building height, massive 30/30 front windows and three paired 2/2 side windows with green shutters become two green slabs, rear vestibule is a blank box, and white clapboard/limestone foundation render beige/green.

Stage-5 changes, addressing that discrepancy first: Front massive 30/30 windows (1.25x2.45 m) flanking centre door; sides rebuilt as three paired 2/2 windows with green accent; four-stage tower raised (pedestal, circular-panel stage, green-louver belfry arches on four faces, tall octagonal tin steeple to 18.2 m); rear vestibule door/windows; white clapboard, limestone foundation band.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (named Salisbury Congregational Church, score 58.4, 6.6m); footprint problem: merged footprint includes rear vestibule bump, modelled as second block.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 f47e4c832519d81ec2889a8f45941713) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
