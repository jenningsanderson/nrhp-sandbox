---
nrhp_ref: '100008825'
name: Dunlow Norfolk & Western Railway Depot
state: west-virginia
county: wayne
city: Dunlow
address: 63 Old Railroad Rd.
gers_id: 3937820c-c44c-46b2-9596-8e8744c64113
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.43155546
lat: 38.022835580000006
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008825.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008825.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008825
anchor:
  lon: -82.43155546
  lat: 38.022835580000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a93a9ad99d9b54c08cde043aee024340fc8ee1b19f9b54c086d91544ee0243408b49c9bc9f9b54c0714dcb59e90243406e9516e49d9b54c07752ba4fe9024340a93a9ad99d9b54c08cde043aee024340
  bbox:
  - -82.4316246
  - 38.0227451
  - -82.4315094
  - 38.0228963
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008825 — Dunlow Norfolk & Western Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate).
Stage-5 fix round (judge HELD 2.90, footprintProblem too-big, rejudge pending, verdict unchanged): walls re-rooted to documented 49x24 ft (14.94x7.32 m) centred in the 16.7x9.9 m footprint, surplus flagged platform/ML overreach; ridge lowered to 5.4 m on the true span; clapboard texture replaced by plain base + board-and-batten geometry at 0.45 m spacing all walls; standing seams added eave-to-ridge both slopes and cross gable; invented end-gable vent windows removed; openings rebuilt as border-frame/accent-panel slabs (no centroid-fan X triangulation); sawn cross-gable framing added (king post + diagonal struts); DUNLOW lettering still not modelled.

## Evidence

1891/92 one-story frame combination depot, board-and-batten siding, documented 49 ft long x 24 ft wide, originally sandstone piers (foundation replaced brick/concrete block), plain gable standing-seam metal roof with wide eaves, exposed scalloped rafter tails, single cross gable on west (road) side with decorative/sawn gable framing and bayed office window beneath, DUNLOW painted on each end gable (lettering not modelled), 6/6 double-hung wood sash with architrave trim, gable-end paneled door with two-light transom, interior ridge chimney with corbelled cap; two waiting rooms north end, office/ticket centre, freight room southern half with large doors east/west/south; platforms removed/cut back. NPS Text/Photos PDFs are 1965-byte not-digitized placeholders; description from WV SHPO inventory form + nomination summary via search results, labelled secondary.

## Match decision

Top candidate score 90.0, point-in-footprint, 164.6 m2, margin 75 over next; isolated N-S rectangle at 63 Old Railroad Rd. Accepted with flag: footprint 16.6x9.9 m exceeds documented 14.9x7.3 m building (likely platform/ML overreach), model rooted to footprint per skill.
Anchor = footprint ring vertex-mean (-82.43155546, 38.022835580000006),
never the NRHP point [-82.43159383399995, 38.02282722900003]. Footprint 164.6 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / secondary evidence and photos.
3. Materials/refinement: palette/texture (board-and-batten geometry), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.4 m. Eave 3.6 m / total 5.4 m (ridge on documented 14.94x7.32 m plan; chimney 5.95) from one-story depot form; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 100008825 Dunlow Norfolk & Western Railway Depot

Independent judge (did not sculpt). Evidence: secondary WV SHPO inventory/nomination summary in README/sculpt.py (NPS Text/Photos not-digitized): 1891/92 one-storey frame combination depot, board-and-batten, documented 49x24 ft, plain gable standing-seam metal roof, wide eaves/scalloped rafter tails, west cross gable with bayed office window, 6/6 sash, freight doors east/west/south, ridge chimney; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Gable depot + west cross gable/bay correct in form, but modelled plan c.16.7x9.9 m and steep wide-eaved roof read barn-like against documented 14.9x7.3 m. |
| Openings/bays | 3.0 | Freight doors on three sides, sash and bayed office window present; counts/positions largely inferred, invented end-gable vent windows, X-triangulation artifacts on door/window panels in render. |
| Features | 3.0 | Rafter-tail brackets, chimney and token battens present; decorative/sawn cross-gable framing minimal, DUNLOW gable lettering absent (noted as not modelled). |
| Materials/color | 3.0 | Pale frame walls/dark metal roof plausible but colour is guessed from secondary evidence, texture is clapboard not board-and-batten, no standing seams. |
| Footprint fit | 2.5 | Point-in-footprint identity is strong, but footprint 164.6 m2 is c.51% over documented c.109 m2 building, likely platform/ML overreach rooted into the walls. |

Final scores: 3.0/3.0/3.0/3.0/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Oversize footprint drives an over-wide, over-long depot (16.7x9.9 m vs documented 49x24 ft / 14.9x7.3 m), distorting roof pitch and proportions.

Specific fix instructions:
- Re-root walls to documented 14.9x7.3 m within the footprint (flag platform overreach) or obtain photo/Mapillary evidence for the larger plan; lower roof pitch accordingly.
- Replace clapboard with board-and-batten relief at regular spacing, add standing seams, remove invented gable vents unless evidenced, fix door/window panel triangulation.
- Add sawn cross-gable framing; lettering may stay unmodelled if noted.
- Regression/detail pass: openings regular, no complexity regression; silhouette cross gable/chimney correct. No prior judged round.

footprintProblem: too-big

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (walls re-rooted 14.94x7.32 m, ridge 5.4 m, cross gable; roof/eaves still dominant); Openings/bays 3.0 (vent windows removed, X-triangulation gone, counts/positions inferred); Features 3.5 (board-and-batten geometry, standing seams, sawn king-post framing; lettering absent); Materials/color 3.5 (batten/seam relief now correct, palette guessed); Footprint fit 3.0 (identity strong, model centred inside 164.6 m2 footprint vs c.109 m2 documented, surplus flagged platform/ML overreach). Regression: no invented vents, regular batten/seam rhythm.

Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Openings remain inferred, oversized dark slabs and colour/DUNLOW lettering are unverified on secondary evidence (NPS PDFs not digitized), despite correct documented plan.
footprintProblem: too-big
