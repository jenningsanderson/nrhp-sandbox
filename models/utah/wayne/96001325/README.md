---
nrhp_ref: 96001325
name: Lee, Charles W. and Leah, House
state: utah
county: wayne
city: Torrey
address: 277 W. 100 North
gers_id: fb37eb02-7efa-45aa-95e0-1910b1300bde
overture_version: 2
status: held
lon: -111.42693376
lat: 38.300512219999995
eave_height_m: 3.0
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001325
anchor:
  lon: -111.42693376
  lat: 38.300512219999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000db78663854db5bc05e58480a762643409b6736d950db5bc07ccd1720762643400cc457e050db5bc0ecaa9be6782643404cd5873f54db5bc0ce35ccd078264340db78663854db5bc05e58480a76264340
  bbox:
  - -111.4270171
  - 38.3004773
  - -111.4268096
  - 38.3005646
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 96001325 — Lee, Charles W. and Leah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Charles W. and Leah Lee House (c.1895, renovated 1995), 277 W 100 North, Torrey. Section 7 + Photos pp.1,3,5 viewed. One-story hall-parlor log house ~21ft9x17ft, centered front door flanking windows, sandstone foundation, half-dovetail logs lime chinking, 4/4 front windows / 4-light casements elsewhere, hipped wood-shingle roof box cornice, sleeping loft; compound bunkhouse/outhouse/octagonal cabin/chicken coop/cistern NOT modelled. Photo shows porch addition beside log block.

## Match decision

Identity-held: nearest candidate 20.6m score 19.4, 168m2 18.1x9.7m E-W trace west of NRHP point, interpreted merged compound trace (house+porch/additions); log house modelled as east portion + porch west within trace. Smaller 328f62f0 38m2 size-perfect but 64m west rejected (likely bunkhouse/outbuilding, no address convergence). Anchor unverified.
Anchor = footprint ring vertex-mean (-111.42693376, 38.300512219999995), never the NRHP
point [-111.42662342499995, 38.30051290400007]. Footprint 168.4 m2, dist 20.6 m,
score 19.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 3.0 m, total 5.2 m. Eave 3.0/hip top 5.2m photo; Overture 2.89m approx. eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Only documented 21ft9x17ft log house modelled (east portion) with near-pyramidal hip; west second volume reduced to low open porch on posts, full merged-trace slab removed, sandstone foundation under house/porch only, dark logs + chinking + half-dovetail corners, 4/4 front vs casement sides. Anchor/trace still merged-compound, unverified. Regression/detail: centred door/flanking windows retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 96001325 Lee, Charles W. and Leah, House (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint-fit: 2/5

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: The merged 168 m2 compound trace is modelled as two near-equal hip-roofed houses side by side; the documented ~21ft9x17ft hall-parlor log house is not legible as the single compact block in the photo.
footprintProblem: merged

## Critique

- East block has centred door flanking windows and log bands, but its hip roof is an elongated ridge form, not the near-pyramidal hip over the compact square-ish log house in the photo.
- The west 'porch addition' is inflated into a second full volume with its own hip roof and large opening; bunkhouse/outbuildings correctly omitted but the slab foundation still spans the whole merged trace.
- Pale clapboard-textured walls with thin bands do not read as half-dovetail logs with lime chinking on a sandstone foundation; 4/4 vs casement distinction absent.

## Fix instructions (next round)

- Model only the documented log house at 21x17 ft scale (east portion) with pyramidal hip, and reduce the west addition to the low porch form actually photographed — or re-match to the size-perfect smaller trace with evidence.
- Remove the full-trace slab, add sandstone foundation, darker logs with chinking and half-dovetail corners, and correct window types.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: West addition is an open carport-like flat slab on two posts, where the photos show an enclosed porch addition with its own pitched roof, windows and door beside the log house.
footprintProblem: merged

- The documented ~21ft9x17ft log house is now legible as the single compact block with near-pyramidal hip, centred door/flanking windows, dark logs, chinking and corner blocks.
- Front door renders as double glazing, windows are oversized, foundation slab still extends under the porch, and the merged-compound trace/anchor remains unverified (smaller size-perfect trace rejected in match notes).

Regression check: Stage-3 to stage-5: improvement in house massing/materials (two near-equal pale houses and full-trace slab gone); porch simplification overshot into a carport form — a feature regression, though openings stayed regular.
