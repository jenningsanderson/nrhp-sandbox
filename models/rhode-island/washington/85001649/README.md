---
nrhp_ref: '85001649'
name: Sanford, Esbon, House
state: rhode-island
county: Washington
city: North Kingstown
address: 88 Featherbed Lane
gers_id: d2daee02-41df-4ba0-9dc5-552762127497
overture_version: 4
status: finished
lon: -71.448023
lat: 41.55104946
eave_height_m: 3.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001649.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001649.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001649
sculpt: sculpt.py
anchor:
  lon: -71.448023
  lat: 41.55104946
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d76d50fbaddc51c08b85c6b887c644406c335f6facdc51c0a36b706c87c64440efcc5f7cacdc51c0fdb671d586c64440fcc56cc9aadc51c0d9e08e8186c6444026e9f582aadc51c0608a17b089c6444019f0e835acdc51c08460fa038ac644403d6aa741acdc51c07ea3c27d89c64440017d6cdcacdc51c0d7d41e9b89c64440b38300cfacdc51c0d18778358ac644405aab2cc0addc51c0607072648ac64440d76d50fbaddc51c08b85c6b887c64440
  bbox:
  - -71.448119
  - 41.5509798
  - -71.4479072
  - 41.5510984
publishable: true
held_reason: null
footprint_problem: none
review_status: stage-5 fix round applied per JUDGE.md; awaiting independent re-judge;
  no score claimed
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 62b721f1-e920-47eb-96b2-9a48b43d2d1a
  rejudge_agent: 4a1a37f5-5449-49a8-96f8-686e4105feb7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001649 — Sanford, Esbon, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Probably 1832, 1.5-storey five-bay gable-roofed Federal/Greek Revival house, centre-hall plan with deceptive central chimney on flank-gable roof, kitchen ell from centre of back with third chimney, granite-block foundation (Section 7).
- Front doorway centred with three-light sidelights, overdoor panel framed by flat pilasters, recessed bolection-moulded panels on corner posts; gable entry porch on north wall of ell, ell roof raised half-storey. Photo p.1 viewed: white clapboard, stone wall/fence front, large central chimney.

## Match decision

Chosen top d2daee02 score 36.6 (>=34) dist 3.4m area 158.1m2; footprint main block plus ell converges, rejected 0c0c231d north neighbour/outbuilding cluster. Identity: strong, held pending judge.
Chosen GERS d2daee02-41df-4ba0-9dc5-552762127497 (Overture version 4, score 36.6,
dist 3.4m, area 158.1m2). Anchor = footprint ring vertex-mean
(-71.44802300000, 41.55104946000), never the NRHP point (-71.44798607199994, 41.55111498700006).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.4m/ridge 6.6m from 1.5 storeys and photo; Overture ML height 4.44m under-reads ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Kitchen ell shrunk with visible raised-half-storey step band and upper
windows; sidelights, flat pilaster pairs, overdoor panel and bolection corner
panels made readable; chimneys brick, foundation granite grey, clapboard
whitened. Judge fix 'add third chimney on ell' NOT applied as an extra stack:
Section 7's third chimney is the ell chimney already modelled (the two front
flues join into the single deceptive central stack), so only two exterior
stacks are documented; ell stack made more prominent instead.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Judge reviews

# Judge — 85001649 Sanford, Esbon, House

Final scores: 3.5/3.5/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Kitchen ell reads as a second full gabled house block and the third (ell) chimney/porch relationship is unclear, weakening the five-bay centre-hall identity.
footprintProblem: none

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 3.5: 1.5-storey flank-gable main block plus rear ell and large central chimney match Section 7/photo; ell is too large/tall and aligned like a continuation, not a centre-back kitchen ell with raised half-storey.
- Openings 3.5: Five-bay front, centred door, gable/attic windows coded; sidelights are not legible and ell windows sparse in render.
- Features 3: Pilaster/overdoor boxes and ell gable porch exist in code but read as plain blocks; bolection panels/corner posts absent; only two chimneys modelled vs documented third chimney.
- Materials 3: White clapboard correct in palette but render beige; chimneys/foundation dark green-grey vs brick chimney and granite-block foundation in text/photo.
- Footprint 4: Strong match (36.6, 3.4 m, main+ell convergence, README).

## Regression / detail pass
No major over-complication; regular sash bowtie-triangulated, and ell silhouette over-scaled. Door surround detail lost rather than exaggerated.

## Concrete fixes
1. Add third chimney on ell; shrink ell and show raised half-storey roof step.
2. Make sidelights + overdoor panel + flat pilasters readable at front door.
3. Recolour chimneys brick, foundation granite grey; whiten clapboard.
4. Fix window shading so five-bay regularity reads.

## Independent re-judge — stage-5
Re-judge scores: 3.5/4/3.5/3.5/4 = 3.7
Verdict: PASS
Largest discrepancy: The kitchen ell still reads as a near-equal second gabled block rather than a subordinate centre-back ell.
footprintProblem: none

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 3.5: 1.5-storey five-bay flank-gable main block with deceptive central stack and rear kitchen ell with raised-half-storey step band and upper windows matches Section 7/photo; ell shrunk since stage-3 but still large. Openings 4: five-bay front reads regularly (bowtie fixed), centred door with three-light sidelights now legible. Features 3.5: flat pilaster pairs, overdoor panel and bolection corner panels are readable, if the corner panels render as plain red strips; on the fixer's rejected fix, the fixer is right on the evidence — Section 7 says the two front flues join and emerge as a single stack and 'a third chimney is located in the kitchen ell', i.e. the third flue is the ell stack already modelled, so only two exterior stacks are documented and adding another would be fabrication; the ell stack is now prominent. Materials 3.5: clapboard whitened, chimneys brick, foundation granite-grey (renders dark); red door/overdoor are undocumented colour choices but minor. Footprint 4: strong match (36.6, 3.4 m, main+ell convergence). No regression; door-surround detail gained without over-complication.
