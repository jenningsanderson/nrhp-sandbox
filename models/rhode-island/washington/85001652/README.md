---
nrhp_ref: '85001652'
name: Pierce, Joseph, Farm
state: rhode-island
county: Washington
city: North Kingstown
address: 933 Gilbert Stuart Rd.
gers_id: 743b2a48-e2f4-4065-8cc7-638a6e3886ac
overture_version: 1
status: held
lon: -71.444665495
lat: 41.52222732
eave_height_m: 3.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001652
sculpt: sculpt.py
anchor:
  lon: -71.444665495
  lat: 41.52222732
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000052a7f22c77dc51c0620be654d7c24440edca78a576dc51c0c9c859d8d3c24440183cf14174dc51c0f86063a8d4c24440c499ba8674dc51c015fe0c6fd6c24440adcdb51e74dc51c0806c4892d6c24440cb2b7c2274dc51c05d209caad6c24440a17ebcfc73dc51c0aa1908b8d6c244409ba7df2a74dc51c02002b3e7d7c24440c4549f5074dc51c068c81ddbd7c24440a136058d74dc51c026016a6ad9c24440d7f03ed873dc51c097a2a6a7d9c24440ee77280a74dc51c0a87d29f2dac244401209f02774dc51c0ae8218e8dac244405914765174dc51c0cb3967fadbc24440e70aa5e576dc51c0fba99619dbc24440053b59c576dc51c079133246dac244409f2a95a677dc51c090f9dbf9d9c24440e7c2ed7577dc51c0e45993b8d8c2444028b27b9777dc51c0c1dfd4acd8c244405e0df56077dc51c02d544843d7c2444052a7f22c77dc51c0620be654d7c24440
  bbox:
  - -71.4448029
  - 41.52209
  - -71.4445706
  - 41.5223382
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
review_status: stage-7 fix round applied per JUDGE.md stage-5 re-judge; awaiting independent
  re-judge; no score claimed
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 1e2fe4d7-3374-4cd2-89ae-d9df5eaa676c
  rejudge_agent: 964b8291-84bd-4442-9f26-91dda58e00ee
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001652 — Pierce, Joseph, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Clapboarded 1.5-storey gambrel-roofed 18th-century house, basically cruciform plan from additions: southern wing oldest mid-18th century, north extension late-18th/early-19th with brick fireplace backed on fieldstone chimney, 19th-century one-storey gable wing milk room/dairy at northeast, west expansion 20th century, stone foundation (Section 7).
- Outbuildings vertical-board/board-and-batten barn, tool shed, hen/pump houses; photo p.1 viewed: gambrel main block left, lower wing right with door, clapboard walls. Modelled house only within merged farm footprint.

## Match decision

Polygon candidates all score 30.0: chosen nearest 743b2a48 dist 59.5m area 360.5m2 as merged farm cluster containing cruciform house; rejected de8942a6 (451.5m2 west), fe12d20e/141a5f35 eastern outbuildings. Identity: complex/merged and assumptive within 18-acre polygon, held.
Chosen GERS 743b2a48-e2f4-4065-8cc7-638a6e3886ac (Overture version 1, score 30.0,
dist 59.5m, area 360.5m2). Anchor = footprint ring vertex-mean
(-71.44466549500, 41.52222732000), never the NRHP point (-71.44463416019614, 41.522873978885556).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.2m/gambrel ridge 6.8m from 1.5 storeys and photo; no Overture height on chosen footprint.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Massing hierarchy rebuilt: dominant southern gambrel, subordinate north
extension, low west expansion, distinct one-storey NE dairy wing; colliding
cross-gable removed. Facade windows/door enlarged and regularised; fieldstone
chimney (roof-grey) differentiated from brick chimney, stone foundation grey.
Outbuildings (barn/sheds) explicitly excluded, house only; which merged-
cluster mass is the house remains unverified on aerial/ground, held.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Stage-7 fix round (per JUDGE.md stage-5 re-judge)

Main gambrel break made legible: break raised to 5.5 m and pulled toward
the eaves (vb_frac 0.24 to 0.30), lower slope ~45 degrees against upper
~22 degrees (stage-5 slopes were both ~33 degrees, reading as a plain
gable); eave/ridge, footprint, GERS and anchor unchanged. Identity within
the merged farm cluster remains unverified, held — not resolved here.
Stage-5 panelization, opening offsets and base colours otherwise kept.
Verified: `uv run python sculpt.py` exit 0, `rounds/stage-7.gltf` hash
matches `candidate.gltf`, `render.png` (z-buffer, principal facade) viewed
against nomination photo. Status held, publishable false, no scores.

## Judge reviews

# Judge — 85001652 Pierce, Joseph, Farm

Final scores: 3/3/2.5/3/2 = 2.7
Verdict: HELD
Largest discrepancy: Cruciform gambrel house is modelled inside a merged farm footprint as colliding gabled blocks, so the documented gambrel main block does not read.
footprintProblem: one-of-several

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 3: Gambrel main, north extension, east/west wings and two chimneys attempt the cruciform plan in Section 7; overlapping roofs (gambrel + two cross gables) collide and the one-storey northeast milk-room wing is not distinct. Photo shows gambrel block left, lower wing right.
- Openings 3: Windows/doors coded on several elevations but small, sparse and bowtie; no clear principal facade.
- Features 2.5: Chimneys present; fieldstone/brick chimney distinction, dairy wing and stone foundation not legible. Outbuildings (barn, sheds) unmodelled per README.
- Materials 3: White clapboard/grey roof plausible; all masses same palette, no vertical-board barn distinction (not modelled).
- Footprint 2: README: merged farm cluster 360.5 m2, 59.5 m from point, assumptive within 18-acre polygon — provisional/complex identity flagged.

## Regression / detail pass
Over-complication: three intersecting roof systems where photo/text show a legible gambrel + lower wings; regular windows shrunk/irregular in render.

## Concrete fixes
1. Rebuild massing hierarchy: dominant gambrel southern block, subordinate north extension, distinct one-storey NE dairy wing; remove colliding cross-gable.
2. Enlarge/regularise facade windows and principal door.
3. Differentiate fieldstone vs brick chimneys and stone foundation.
4. Confirm which footprint mass is the house within merged cluster; model or explicitly exclude outbuildings.

## Independent re-judge — stage-5
Re-judge scores: 3/3.5/3/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: The dominant southern block's roof reads as a plain steep gable in render, not the documented gambrel, so the house's defining silhouette is lost.
footprintProblem: one-of-several

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 3: hierarchy is rebuilt since stage-3 — dominant southern block, subordinate north extension, low west expansion and distinct one-storey NE dairy wing, colliding cross-gable removed, approximating the cruciform plan of Section 7/photo; but the main roof slope shows no gambrel break, and the dairy wing's gable end is blank. Openings 3.5: facade windows/door enlarged and regularised, bowtie shading gone, principal facade legible. Features 3: fieldstone chimney (roof-grey) now differentiated from the brick chimney and stone foundation grey, per Section 7; beaded corner posts and dairy-wing detail not legible, outbuildings explicitly excluded as documented. Materials 3.5: white clapboard/grey roof plausible and chimney distinction real; all masses still share one palette. Footprint 2: merged 360.5 m2 farm cluster 59.5 m from the point within the 18-acre polygon — which mass is the house remains unverified on aerial/ground (README), so identity holds it. Regression check: stage-3 roof collision fixed, but gambrel-to-gable silhouette loss is the remaining detail error.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3/3.5/2 = 3.1
Verdict: HELD
Largest discrepancy: Which mass in the merged 360.5 m2 farm cluster is the house remains unverified, so the model's identity within the cluster is assumptive.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Hash verified candidate.gltf == rounds/stage-7.gltf. Massing 3.5: the gambrel fix is verified — the southern block's break now reads clearly in render, steep lower slope against shallow upper slope, restoring the defining silhouette lost at stage-5; dominant gambrel, subordinate north extension, low west expansion and distinct one-storey NE dairy wing approximate the cruciform plan of Section 7/photo. Openings 3.5: facade windows and principal door are enlarged, regular and legible, with no bowtie shading. Features 3: fieldstone chimney differentiated from the brick chimney and stone foundation present, but beaded corner posts and dairy-wing detail are not legible and outbuildings are explicitly excluded. Materials 3.5: white clapboard and grey roof are plausible and the chimney distinction is real, though all masses share one palette and the foundation band renders near-black. Footprint 2: merged farm cluster 59.5 m from the point within the 18-acre polygon, identity unverified on aerial/ground (README), so HELD. No regression versus stage-5.
