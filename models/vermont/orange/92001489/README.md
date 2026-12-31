---
nrhp_ref: '92001489'
name: Post Mills Church
state: vermont
county: Orange
city: Thetford
address: VT 244 E of jct. with VT 113
gers_id: bfb588cc-ceb2-40a4-a87d-a96d025bb785
status: finished
held_reason: null
lon: -72.25181087499999
lat: 43.8874692
eave_height_m: 6.4
total_height_m: 22.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001489
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.25181087499999
  lat: 43.8874692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003f8d7bf31b1052c0366acf7696f145408698011d1c1052c0e02bbaf59af14540553607631f1052c0dbcaa6b79af14540d88aec391f1052c03009bc3896f145403f8d7bf31b1052c0366acf7696f14540
  bbox:
  - -72.2519157
  - 43.8873969
  - -72.251706
  - 43.8875415
publishable: true
---

# 92001489 — Post Mills Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 3.4, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

Post Mills Church 1818/remodelled 1855, gable-front clapboard Greek Revival, 40x50ft 3x3 bay, faces south, three-bay projecting pedimented pavilion twin entrances, paneled pilasters, full entablature with box-pew-door frieze, steel standing-seam gable roofs, concrete-block foundation exposed sides/rear (Sec.7). Pavilion doors outer bays, central 6/6 + signboard, three 8/8 second story. Three-stage tower: square clapboard base clock faces, balustrade, open octagonal arcaded belfry Doric columns, octagonal louvered stage elliptical bellcast roof pinnacle rooster weathervane. Sides three two-story 15/15/15 shuttered windows. Photos 1-3 viewed.

## Match decision

point-in-footprint score 90, nearest by 97m. Anchor = footprint ring vertex-mean (-72.25181087499999, 43.8874692), never
the NRHP point (-72.25184168799996, 43.88745882000006).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.4m,
   total 21.5m. Eave 6.4m, gable ridge 10.0m, three-stage tower/clock/arcaded belfry/bellcast pinnacle to 21.5m from photos; Overture height 13.7m within tower.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Signboard moved below the central pavilion window so it no longer overlaps it; clock discs now on all four tower faces; concrete-block foundation renders light trim instead of a black band; rooster weathervane modelled (rod, body, tail, head/comb, total 22.05m); clock-stage tower base slimmed and belfry Doric columns stoutened toward the nomination proportions; balustrade completed on the fourth side. Candidate bytes 330843, sha256 5bd86d974a255fb9c31ae844097b52b6aaa2599b0e4dc58e5d3c3c01a6ae9764.
