---
nrhp_ref: '15000376'
name: First Congregational Church of Cornwall Parsonage
state: vermont
county: Addison
city: Cornwall
address: 18 VT 74
gers_id: 33f33392-249c-4030-854f-7132cedca56b
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7: main block/ell separation, entry porch, north vestibule and west shed-porch window
  row improve stage 3. Remaining: triangular multi-light gable window renders as a round blue disc (silhouette-detail
  regression), Queen Anne porch is a small hipped slab on thin posts, ell masses still merge, and chimneys
  are cream sticks.'
lon: -73.210268475
lat: 43.960711125
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000376
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7: main block/ell separation, entry porch, north vestibule and west shed-porch window
    row improve stage 3. Remaining: triangular multi-light gable window renders as a round blue disc (silhouette-detail
    regression), Queen Anne porch is a small hipped slab on thin posts, ell masses still merge, and chimneys
    are cream sticks.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 3
footprint_problem: merged footprint main block + ell; porches modelled as additions
sculpt: sculpt.py
anchor:
  lon: -73.210268475
  lat: 43.960711125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000060c0dc38734d52c09d60a4bcfbfa4540521dbcc0764d52c0e59cd843fbfa45407036678e764d52c0c8618b38f8fa4540c4c19437764d52c0ecdb4944f8fa4540a635bc0f764d52c0dc9035d9f5fa4540a7c8c628744d52c0a030cd19f6fa4540c4549f50744d52c0453bb885f8fa45407ed98706734d52c016e52db2f8fa454060c0dc38734d52c09d60a4bcfbfa4540
  bbox:
  - -73.2103731
  - 43.9606277
  - -73.2101456
  - 43.9608074
publishable: false
---

# 15000376 — First Congregational Church of Cornwall Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Cornwall Parsonage: 3x3-bay 2.5-story gable-front sidehall dwelling, two-part south ell, slate foundation/roof, wood clapboard, plain corner boards, boxed cornice returns (Sec.7).
- Regular 6/6 sash, triangular multi-light east gable window, off-centre interior brick ridge chimney, ell chimneys.
- Queen Anne entry porch at east first bay, c.1900 north entry vestibule, enclosed west full-width shed porch; ell 1.5-story north + 1-story south.

## Match decision

confident (point-in-footprint, score 90). Chosen 33f33392-249c-4030-854f-7132cedca56b score 90.0, dist 0.0m,
area 257.0m2, Overture height 7.1, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.210268475, 43.960711125), never the NRHP point [-73.21024299999993, 43.96071100000006].
Footprint problem: merged footprint main block + ell; porches modelled as additions.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.6m from 2.5 stories; Overture height 7.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5,
openings_bays 2.5, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Photos not digitized, judged on Sec.7: 3x3-bay sidehall main block and two-part ell merge, Queen Anne entry porch/north vestibule/west shed porch are thin slabs, regular 6/6 sash are irregular, triangular gable window is tiny, and slate foundation/roof are flat dark bands.

Stage-5 changes, addressing that discrepancy first: Main block/ell separated by cornice+foundation bands; Queen Anne entry porch rebuilt open (posts, rail, brackets, hipped roof); north vestibule mass+door and enclosed west shed porch window row added; triangular gable window enlarged; brick chimneys smaller; slate foundation/roof palette.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, score 90); footprint problem: merged footprint main block + ell; porches modelled as additions.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 50950277a877a55b2c3b11ec61714715) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
