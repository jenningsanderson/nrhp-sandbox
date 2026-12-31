---
nrhp_ref: '05001617'
name: Farnham Farm
state: rhode-island
county: Newport
city: Portsmouth
address: 113 Mount Pleasant Ave.
gers_id: e6f00c2a-4eb5-4240-b650-0b511b943cbc
overture_version: 4
status: held
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive polygon-overlap match score 33.7 dist 36.3m; axis
  vs nomination compass flagged; identity provisional
footprint_problem: one-of-several
lon: -71.3217003
lat: 41.600565
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001617.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001617.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001617
sculpt: sculpt.py
anchor:
  lon: -71.3217003
  lat: 41.600565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009483d90498d451c09baf928fddcc4440b3a2bc4596d451c00c0f50d0dccc4440b9aa477595d451c01cb05010e1cc4440d02bf93397d451c03f106ad0e1cc44409483d90498d451c09baf928fddcc4440
  bbox:
  - -71.3217785
  - 41.6004887
  - -71.3216222
  - 41.6006413
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive polygon-overlap match score 33.7 dist 36.3m; axis
    vs nomination compass flagged; identity provisional
  sculptor_agent: b04b3bdb-e7d9-4237-a66d-e180ca5172ad
  judge_agent: e77d93d8-257a-44bc-a41c-351054b54efb
  fix_agent: 0864c462-2d86-40a1-aa2b-d5affeea4682
  rejudge_agent: 426f3d47-26ce-4344-b6e0-2c12cafda43e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001617 — Farnham Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate
(sha256 `ec4e9804fc0966dd8d0a7d8c08bf39b7cdff12e0b095aea0106032ffedf718c0`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0, 2026-12-31) and by hash
equality with `rounds/stage-3.gltf`. Facade-facing renders checked against
nomination text/photos; blank walls and glazing fixed before finishing.
**Stage-5 fix sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

House: c.1805 centre "1½ stories", flank-gable, four-bay south front, centre entrance flanked by two windows west and one east, small interior brick chimney, 6/6 sash, cedar shingles south/west and vinyl north/east, rubblestone foundation. East addition c.1872 two stories, square plan, hip roof, set back from front plane. West addition 1898 two stories, square plan, gable roof, one-story shed-roof south porch with plain posts. Barn north across farmyard and milk house west are separate complex buildings, not modelled. Photos PDF is the not-digitized placeholder; evidence is Section 7 text only.

## Match decision

Top candidate e6f00c2a-4eb5-4240-b650-0b511b943cbc, Overture v4, score 33.7, dist 36.3 m, area 136.2 m², polygon-overlap 1.00, south of the NRHP point. Second candidate c8451653 (30.0, 79.7 m, 77.9 m², NE) is a smaller farm building/fragment. On isolated Prudence Island only 11 pool buildings lie within 400 m; the larger southern footprint is taken as the house by size and position south of the yard. Assumptive/provisional, flagged; footprint long axis is NNE so the model axis follows the footprint and nomination compass directions are treated as approximate.
Anchor = footprint ring vertex-mean (-71.3217003, 41.6005650), never the NRHP point.

## Sculpt notes

Three-section house along footprint long axis: 1½-storey gabled centre, taller hip-roof east addition set back from front, two-storey gabled west addition with shed porch on plain posts, brick chimney, subdivided dark sash, weathered shingle walls, rubblestone base band. Heights: centre eave 4.2 m/ridge 6.4 m; additions eave 5.6 m, west ridge 8.2 m (Overture h3.9 rejected).
Explicit documented `baseColorFactor` on every material (wall/roof/accent/
trim) verified in the glTF; long walls/roofs/gables panelized (~0.6–1.8 m);
opening planes proud of walls; subdivided glazing as coherent dark grids;
signature features at documented scale. Unseen elevations follow the
documented rhythm; fine ornament is bands/blocks. Held, publishable false.

## Stage-5 fix (after independent stage-3 judge mean 3.10, held)

Centre 6/6 sash reduced 0.95x1.60m to 0.78x1.40m documented scale (upper 0.68x0.70m); chimney black accent -> brick-red explicit material; base -> lighter rubblestone; cedar shingle (centre south/west, weathered brown, clapboard-course texture) differentiated from pale smooth vinyl (centre north/east + both additions, per Section 7 east cedar covered by vinyl, west vinyl). ORIENTATION ASSERTION LABELLED, NOT PROVEN: south front = -v following footprint NNE axis, nomination compass conflicts; identity assumptive, held flags kept, no GERS/footprint/anchor change.
Explicit documented `baseColorFactor` on every material including extra
documented materials, panelized walls/openings, proud openings, subdivided
glazing grids, valid texture kind. Candidate = `rounds/stage-5.gltf`
(sha256 `5e0be676eb5337819bd736dcf7bccd01007436217821eb6fddd10070f3ad1119`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality.
Facade render `render.png` checked (az 0/90/180/270; Bourne az270 west front
plus numeric checks due to render load). Held, publishable false.

## Judge reviews

# Judge review — 05001617 Farnham Farm (Newport tranche N1, independent judge, stage-3)

Independent depth-2 judge; did not sculpt this model. Candidate hash verified
equal to rounds/stage-3.gltf (md5 match) before judging. Own facade-facing
z-buffer renders at az 0/90/180/270 in cache-newport-1/judge-renders/judge-05001617.png,
checked against README, nomination Section 7 text and digitized photos where present.

## Final scores
- massing: 3.5
- openings: 3.0
- features: 3.5
- materials: 3.0
- footprint: 2.5
- mean: 3.10

## Verdict
fail

## Largest discrepancy
Identity/orientation unverified — assumptive footprint with axis-vs-compass conflict; centre front windows oversized and chimney/base near-black rather than brick/rubblestone.

## footprintProblem
one-of-several

## Identity
Assumptive identity NOT proven: score 33.7, 36.3 m, polygon-overlap, larger southern of few Prudence Island footprints; barn/milk house unmodelled; footprint axis NNE conflicts nomination compass, so south-front orientation is asserted, not verified. Photos PDF not digitized (1p placeholder) — Section 7 text only.

## Justification
Three-section massing reads correctly in own az0/90/180/270 z-buffer renders: low 1.5-storey centre, taller hip east addition set back, gabled west addition with shed porch on posts, centre door flanked 2W/1E, small chimney. No blank walls/shards. Colours plausible shingle but uniform (cedar S/W vs vinyl N/E distinction absent).

## Fix list
- Verify identity/orientation against imagery/address before any publishable claim; keep held assumptive
- Brick-red chimney, lighter rubblestone base, differentiate cedar vs vinyl elevations
- Reduce centre sash to documented 6/6 scale

## Independent re-judge — stage-5

Independent depth-2 re-judge; did not sculpt/fix this model. Candidate verified
equal to rounds/stage-5.gltf, sha256 prefix 5e0be676. Own facade-facing
renders az0/90/180/270 in cache-newport-1/judge-renders/rejudge5-05001617.png
(stage-3 comparison rejudge5-05001617-stage3.png), checked against JUDGE history,
README, nomination Section 7 and cached photos where digitized. Regression
check vs stage-3 included.

### Re-judge scores
- massing: 3.5
- openings: 3.5
- features: 3.5
- materials: 3.5
- footprint: 2.5
- mean: 3.30

### Verdict
HELD

Pass bar mean>=3.5, none<3, footprint>=3 not met: footprint 2.5 < 3 and mean 3.30 < 3.5.

### Largest discrepancy
Identity/orientation still assumptive and unproven (one-of-several, NNE footprint axis vs nomination compass); geometry fixes do not resolve it.

### footprintProblem
one-of-several

### Identity
Assumptive identity NOT proven, unchanged: score 33.7, 36.3 m, polygon-overlap, larger southern Prudence Island footprint; barn/milk house unmodelled; south-front orientation labelled in README as asserted following footprint axis, not proven. Photos not digitized, Section 7 text only.

### Justification
Own az0/90/180/270 renders (cache-newport-1/judge-renders/rejudge5-05001617.png) vs stage-3: centre sash now documented scale (0.78x1.40 m, upper smaller) no longer oversized; chimney brick-red, base lighter rubblestone; centre south/west weathered cedar brown clearly differentiated from pale vinyl north/east and both additions (az90 vs az270). Three-section massing, hip east / gabled west additions set back, shed porch on posts, centre door 2W/1E retained. No regression, shards or blank walls vs stage-3.

### Fix list
- Verify identity/orientation against imagery/address before any publishable claim; keep held assumptive
- No further geometry fix required for stage-5 claims
