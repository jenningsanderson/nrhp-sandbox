---
nrhp_ref: '98000906'
name: Fairlee Railroad Depot
state: vermont
county: Orange
city: Fairlee
address: Between US 5 and Boston and Maine Railroad Tracks
gers_id: 277ee325-89b9-45cd-83c6-78bfe20c0e1c
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Freight doors corrected
  to the documented four (two east/track, two west/Main St) with regular symmetric window rhythm, deep
  maroon clapboard with cream trim, broad 0.75 m eaves/rakes, bay-window pole removed and brick ridge
  chimney fix the stage-3 discrepancy with no regression to 30.5x74.5 ft gable massing or bay window;
  still held because freight/bay detail and any signage are plain, foundation pier/skirt-board change
  at the southerly addition is not readable, and the 257 m2 outline remains inflated vs documented 211
  m2.
lon: -72.1441325
lat: 43.9063825
eave_height_m: 3.9
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000906
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Freight doors
    corrected to the documented four (two east/track, two west/Main St) with regular symmetric window
    rhythm, deep maroon clapboard with cream trim, broad 0.75 m eaves/rakes, bay-window pole removed and
    brick ridge chimney fix the stage-3 discrepancy with no regression to 30.5x74.5 ft gable massing or
    bay window; still held because freight/bay detail and any signage are plain, foundation pier/skirt-board
    change at the southerly addition is not readable, and the 257 m2 outline remains inflated vs documented
    211 m2.
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
footprint_problem: outline 257m2 vs documented 211m2 inflated; modelled at documented dimensions inside
  footprint
sculpt: sculpt.py
anchor:
  lon: -72.1441325
  lat: 43.9063825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d6e3bed53a0952c00b7a6f0c01f4454073a087da360952c0b68311fb04f4454060014c19380952c0a3b08ba207f44540c34483143c0952c0f8a6e9b303f44540d6e3bed53a0952c00b7a6f0c01f44540
  bbox:
  - -72.144292
  - 43.906282
  - -72.143973
  - 43.906483
publishable: false
---

# 98000906 — Fairlee Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 2.8, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

Fairlee Railroad Depot, 30ft6x74ft6, simple gable roof ~10/12 dark gray asphalt (orig wood shingle), wall height floor-to-plate ~12ft, 3x8ft4 bay window track (east) side shallow hipped metal roof, wood frame clapboard, broad eaves/rakes, square brick chimney ridge +3ft, brick foundation except southerly ~24ft addition on piers skirt boarding, 6/6 sash gable/freight + 2/2 newer, four freight sliding doors 6x6ft9 (two east track, two west Main St), pass doors north/east, deep maroon/red clapboards cream trim in 1997 (orig B&M cream/maroon) (Sec.7). Photos 1-3 viewed.

## Match decision

point-in-footprint score 90, nearest by 242m; Fairlee Town Hall footprint rejected (separate listing). Anchor = footprint ring vertex-mean (-72.1441325, 43.9063825), never
the NRHP point (-72.14406084199999, 43.90646710500005).
Footprint problem: outline 257m2 vs documented 211m2 inflated; modelled at documented dimensions inside footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.9m,
   total 8.1m. Wall plate 3.9m (12ft), gable ridge 7.7m (10/12 pitch, 30.5ft wide), chimney 8.1m; Overture height 7.7m matches ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Freight doors corrected to the documented four (two east/track, two west/Main St), removing the two extra doors, with a regular symmetric window rhythm; deep maroon clapboard now renders maroon (wall baseColorFactor, cream trim, dark accent); broad eaves/rakes modelled (0.75m roof overhang); the 8m pole at the bay window removed; brick ridge chimney in wall material. Candidate bytes 167522, sha256 811ec8c2eb0ba6ef1d3412bb7d50d6b7c416000c8a843469eddff800414edff1.
