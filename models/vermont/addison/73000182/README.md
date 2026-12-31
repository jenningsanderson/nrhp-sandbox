---
nrhp_ref: '73000182'
name: Strong, Gen. Samuel, House
state: vermont
county: Addison
city: Vergennes
address: 64 W. Main St.
gers_id: 2303f03a-fcdc-44c9-885d-d0415debe5d3
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Shallow triangular
  pediment over three central bays, centre door with fanlight and open side porch improve stage 3. Remaining:
  oval window is an oversize solid green disc, louvered shutters/first-story cornices merge into green
  sash slabs, Doric side porch roof is hipped rather than pedimented, and rear L ell is not readable in
  the footprint rectangle.'
lon: -73.257884225
lat: 44.163992925
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000182
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Shallow triangular
    pediment over three central bays, centre door with fanlight and open side porch improve stage 3. Remaining:
    oval window is an oversize solid green disc, louvered shutters/first-story cornices merge into green
    sash slabs, Doric side porch roof is hipped rather than pedimented, and rear L ell is not readable
    in the footprint rectangle.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 3
footprint_problem: footprint rectangle is main block; rear L ell merged/not separate in footprint
sculpt: sculpt.py
anchor:
  lon: -73.257884225
  lat: 44.163992925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000005a3923a815052c047c66af3ff14464034f3e49a825052c0020c70e6fc144640cacffc20815052c00240ba7dfb1446407d21e4bc7f5052c0b33ade89fe14464005a3923a815052c047c66af3ff144640
  bbox:
  - -73.2579715
  - 44.1639249
  - -73.2577965
  - 44.164061
publishable: false
---

# 73000182 — Strong, Gen. Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Gen. Samuel Strong House: large 2-story frame L-shaped hip-roof house, clapboard, pediment over three central bays with large oval window (Sec.7).
- Elaborate centre door flanked by pilasters, fanlight and pediment repeating entablature; square windows with louvered shutters, first-story cornices.
- East facade four bays with 1-story pedimented Doric side-entry porch, two columns; tall chimneys at east/west ends and north ell.

## Match decision

confident (point-in-footprint, score 90). Chosen 2303f03a-fcdc-44c9-885d-d0415debe5d3 score 90.0, dist 0.0m,
area 107.2m2, Overture height 7.3, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.257884225, 44.163992925), never the NRHP point [-73.25790431599995, 44.16394059400005].
Footprint problem: footprint rectangle is main block; rear L ell merged/not separate in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/hip 8.8m/pediment 9.8m; Overture height 7.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5,
openings_bays 2.5, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Pediment over three central bays becomes a dormer-like box with a distorted oval window, centre door fanlight/pilasters and louvered shutters/first-story cornices are absent, Doric side porch is boxy, rear L ell is distorted, and tall chimneys are oversize black stacks, one apparently floating.

Stage-5 changes, addressing that discrepancy first: Pediment over three central bays rebuilt as shallow triangular pediment on entablature (was dormer box) with oval window on its face; centre door pilasters+fanlight; louvered green shutters and first-story cornices on front sash; Doric side porch opened with stouter columns/entablature/pediment roof; chimneys brick, narrower, seated in hip roof (not floating).
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, score 90); footprint problem: footprint rectangle is main block; rear L ell merged/not separate in footprint.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 7e68c069fb66ac2c3f0a69c57ad60c45) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
