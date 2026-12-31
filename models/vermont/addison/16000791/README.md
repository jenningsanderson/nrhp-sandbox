---
nrhp_ref: '16000791'
name: Stone, Ruth, House
state: vermont
county: Addison
city: Goshen
address: 788 Hathaway Rd.
gers_id: 87551bd0-d6e1-4f65-83ab-5cefa6e82655
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Photos not digitized;
  Big House only. Four dormers, long screened wing porch and white/metal palette are present. Remaining:
  dormers are tiny/sunk in the roof slope, screened porch posts/rafter tails are thin sticks with no screen
  read, exterior concrete-block chimney is an oversize cream shaft, and Little House/Chapel remain omitted.'
lon: -72.99894396666666
lat: 43.85345206666667
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000791.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000791.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000791
  substitute: Photos PDF not digitized; Section 7 text primary
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Photos not digitized;
    Big House only. Four dormers, long screened wing porch and white/metal palette are present. Remaining:
    dormers are tiny/sunk in the roof slope, screened porch posts/rafter tails are thin sticks with no
    screen read, exterior concrete-block chimney is an oversize cream shaft, and Little House/Chapel remain
    omitted.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 3
footprint_problem: 'complex property: Big House only; Little House/Chapel/gravesite not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.99894396666666
  lat: 43.85345206666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d902e731ef3f52c0caf385353aed4540aacc391ded3f52c02fb9f6aa3aed4540c2f462cded3f52c038633d5a41ed4540bbe93b64ef3f52c0148d5a0641ed4540688fbc18ef3f52c045798b2c3eed45409dd09096ef3f52c0d40561133eed4540d902e731ef3f52c0caf385353aed4540
  bbox:
  - -72.9989983
  - 43.8533389
  - -72.9988473
  - 43.8535569
publishable: false
---

# 16000791 — Stone, Ruth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

Materials gap/substitute: Photos PDF not digitized; Section 7 text primary

## Evidence (Section 7 / nomination materials)

- Ruth Stone House Big House: main block north + wing south, both gable roofs N-S, main 1.5-story, wing 1-story with full-width front porch, white clapboard, rubble foundation (Sec.7).
- Galvanized standing-seam metal roof, two chimneys (brick + concrete-block exterior east), four gabled dormers on main block.
- Wing set back half depth, long narrow screened porch with exposed rafter tails; Little House/Chapel across road separate, not modelled. Photos PDF not digitized.

## Match decision

confident (point-in-footprint, score 90). Chosen 87551bd0-d6e1-4f65-83ab-5cefa6e82655 score 90.0, dist 0.0m,
area 213.0m2, Overture height 6.5, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.99894396666666, 43.85345206666667), never the NRHP point [-72.99891999999994, 43.85346000000004].
Footprint problem: complex property: Big House only; Little House/Chapel/gravesite not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.2m from 1.5 stories; Overture height 6.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3,
openings_bays 2, features 2.5, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Photos not digitized; Big House only, Little House/Chapel omitted. Four gabled dormers reduce to about two readable, long screened wing porch is a thin slab on stick posts without rafter tails, windows are sparse/irregular, and white clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: Big House only (Little House/Chapel flagged). Four gabled dormers now in a row on the main front slope, enlarged; long screened wing porch: thicker roof, six posts, full screen-rail grid and exposed rafter tails; exterior concrete-block chimney at wing east end plus brick chimney smaller; white clapboard/metal roof.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, score 90); footprint problem: complex property: Big House only; Little House/Chapel/gravesite not modelled.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 49e2769d9a6ac63c058817c1671230e5) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
