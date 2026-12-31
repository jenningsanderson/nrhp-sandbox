---
nrhp_ref: '92000094'
name: Hayward and Kibby Mill
state: vermont
county: Orange
city: Tunbridge
address: Spring Rd. at First Branch, White R.
gers_id: d0562ba5-d3f3-4ce8-8c5c-4acc1f34eee8
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Asymmetric roof
  with ridge at the brick/sawmill junction, raised brick eaves wall, dark open first story under sloped
  two-bay dock roof, relocated freight entrance, wood chute and documented brick/wood colours fix the
  stage-3 roof-through-wall failure with no massing regression; still held because east-gable 12/12 windows
  and tie-rod/chute detail are sparse or barely readable, side/rear openings are generic, and the merged
  368 m2 outline remains far larger than the documented 212 m2 mill.
lon: -72.49141919
lat: 43.891374459999994
eave_height_m: 6.2
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000094
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Asymmetric roof
    with ridge at the brick/sawmill junction, raised brick eaves wall, dark open first story under sloped
    two-bay dock roof, relocated freight entrance, wood chute and documented brick/wood colours fix the
    stage-3 roof-through-wall failure with no massing regression; still held because east-gable 12/12
    windows and tie-rod/chute detail are sparse or barely readable, side/rear openings are generic, and
    the merged 368 m2 outline remains far larger than the documented 212 m2 mill.
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: merged outline 368m2 vs documented mill 212m2 includes dock/appendages; documented
  mill modelled inside; duplicate GERS claim with covered bridge resolved to mill
sculpt: sculpt.py
anchor:
  lon: -72.49141919
  lat: 43.891374459999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003bfbca83741f52c021a2e2491cf245409f5b4304771f52c0c3b986191af24540b8191307751f52c0fb54ba6015f24540a1c6736c731f52c0d1a1c2c716f24540f50c86df721f52c0d7080e7915f24540852c66df701f52c04da9013917f24540e45f15b9711f52c070a7be3d19f24540f53d343d721f52c0ca20d2ca18f24540e3e6afeb721f52c0fed137691af24540bf3b4382731f52c0b75384e519f245403bfbca83741f52c021a2e2491cf24540
  bbox:
  - -72.4916392
  - 43.8912774
  - -72.4912642
  - 43.8914883
publishable: false
---

# 92000094 — Hayward and Kibby Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 2.5, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

Hayward and Kibby Mill: c.1820 1.5-story brick grist mill banked east gable above exposed basement + c.1870 2.75-story wood sawmill attached south, high gable roof spans both, standing-seam metal, overall 53x43ft (Sec.7). East facade brick right: main entrance diagonal-board door, 12/12 window, wood chute, two 12/12 in gable, tie-rod ends; wood left: open first story, two-bay shed loading dock square posts, freight entrance double diagonal doors second story, 12/12 windows. Brick stove chimney off-center ridge. Dam/blacksmith/bridge are separate resources not modelled. Photos 2-4 viewed (east, north brick, river).

## Match decision

point-in-footprint score 90, named 'Stephen Mack Sawmill building'; DUPLICATE CLAIM: same GERS is top candidate for Mill Covered Bridge 74000243 (structure tier S) - building wins, bridge unmatched never forced, its own named bridge footprint 826cba1f noted in bridge entry; blacksmith shop candidate rejected. Anchor = footprint ring vertex-mean (-72.49141919, 43.891374459999994), never
the NRHP point (-72.49156594099998, 43.89135304400003).
Footprint problem: merged outline 368m2 vs documented mill 212m2 includes dock/appendages; documented mill modelled inside; duplicate GERS claim with covered bridge resolved to mill.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.2m,
   total 13.2m. Brick block eave 5.4m, sawmill eave 8.6m, shared high gable ridge 12.6m, chimney 13.2m; Overture height 14.0m above ridge. Documented 53x43ft modelled inside merged outline.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Roof rebuilt asymmetric as documented: ridge at the brick/sawmill junction (11.8m), north slope to the low brick eave, south slope to the sawmill eave a story higher, so the wood wall no longer pokes through the slope and gable windows are not occluded (gable infill panelized in strips); brick north eaves wall raised for the exposed ground story with an upper window row; open first story is now a dark recess under a sloped two-bay shed dock roof (not glazed bands under a flat slab), freight entrance moved to the left-end bay opening onto the dock roof, wood chute added below the brick window, chimney straddles the ridge; brick/wood colours render as documented. Merged outline remains flagged. Candidate bytes 236152, sha256 783d83064b17aa116a377d063aa03fb2375a1ebb6461dd055f0cbc7be89e83a3.
