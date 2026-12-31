---
nrhp_ref: '07000125'
name: Wilbor House
state: rhode-island
county: Newport
city: Little Compton
address: 548 W. Main Rd.
gers_id: 1cf50fd1-fd0b-40b5-aff9-dfeab6c3a440
overture_version: 2
status: held
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive match score 24.3 dist 15.7m; museum outbuildings
  unmodelled; identity provisional
footprint_problem: one-of-several
lon: -71.18585
lat: 41.4951597
eave_height_m: 5.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000125
sculpt: sculpt.py
anchor:
  lon: -71.18585
  lat: 41.4951597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e3fa777de6cb51c08869dfdc5fbf4440a94a5b5ce3cb51c03acc971760bf444032005471e3cb51c0396403e962bf44406cb07092e6cb51c0567daeb662bf4440e3fa777de6cb51c08869dfdc5fbf4440
  bbox:
  - -71.185948
  - 41.495113
  - -71.185752
  - 41.495206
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
    iteration continues; assumptive match score 24.3 dist 15.7m; museum outbuildings
    unmodelled; identity provisional
  sculptor_agent: b04b3bdb-e7d9-4237-a66d-e180ca5172ad
  judge_agent: e77d93d8-257a-44bc-a41c-351054b54efb
  fix_agent: 0864c462-2d86-40a1-aa2b-d5affeea4682
  rejudge_agent: 426f3d47-26ce-4344-b6e0-2c12cafda43e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000125 — Wilbor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate
(sha256 `5f22dc16f9a299a0d33c0c2e4116c2d0df309de96d94f7cd1d420652b9280fe4`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0, 2026-12-31) and by hash
equality with `rounds/stage-3.gltf`. Facade-facing renders checked against
nomination text/photos; blank walls and glazing fixed before finishing.
**Stage-5 fix sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

Main block approx "41 ft east-west × 30 ft north-south", 4-bay × 2-bay, 2½ storeys, south-facing, large centre chimney, moderately pitched side-gable wood-shingle roof with gable returns, unpainted shingles except south clapboards, white plank trim, rubblestone foundation, centre south entrance with five-light transom, second-storey windows shorter and close to eaves. North ell 1½ storeys at west end; northeast ell two storeys, lower ridge. Three ridge chimneys total. Museum outbuildings not modelled.

## Match decision

Top candidate 1cf50fd1-fd0b-40b5-aff9-dfeab6c3a440, Overture v2, score 24.3, dist 15.7 m, area 150.7 m², east-west rectangle 16.3 × 10.3 m south of the NRHP point, matching main-block axis/size with ells merged. Assumptive (nearest ≤25 m with road/plan convergence), flagged; complex one-of-several.
Anchor = footprint ring vertex-mean (-71.1858500, 41.4951597), never the NRHP point.

## Sculpt notes

Main 2½-storey block with south front and centre door, lower north ell at west end, northeast ell, side-gable roofs, three chimneys, weathered shingle walls, white trim/corner boards, dark subdivided sash, rubblestone base. Heights: main eave 5.4 m/ridge 8.4 m; ells lower (Overture h3.64 rejected).
Explicit documented `baseColorFactor` on every material (wall/roof/accent/
trim) verified in the glTF; long walls/roofs/gables panelized (~0.6–1.8 m);
opening planes proud of walls; subdivided glazing as coherent dark grids;
signature features at documented scale. Unseen elevations follow the
documented rhythm; fine ornament is bands/blocks. Held, publishable false.

## Stage-5 fix (after independent stage-3 judge mean 3.00, held)

Detached black shard below NE ell and floating base/chimney fragments removed (bulkhead re-attached to NE ell south face; ell base bands now exposed faces only with per-ell outward centres); ells rebuilt overlapping main walls with clean roof intersections at documented lower ridges/proportions compressed into merged footprint (N ell 1.5-storey eave 3.7/ridge 5.5m; NE ell widened 3.0->3.8m, eave 4.7/ridge 6.5m, not tower-like); chimneys brick-red, base lighter rubblestone, south clapboard (pale) vs shingle elsewhere, second-storey windows shorter (1.20m) and close to eaves. Identity assumptive, held flags kept, no GERS/footprint/anchor change.
Explicit documented `baseColorFactor` on every material including extra
documented materials, panelized walls/openings, proud openings, subdivided
glazing grids, valid texture kind. Candidate = `rounds/stage-5.gltf`
(sha256 `430bdf233ee185a1f1d2c1d5288e3d54b5724b1c5b9a9bcaf431b8d85d498ba2`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality.
Facade render `render.png` checked (az 0/90/180/270; Bourne az270 west front
plus numeric checks due to render load). Held, publishable false.

## Judge reviews

# Judge review — 07000125 Wilbor House (Newport tranche N1, independent judge, stage-3)

Independent depth-2 judge; did not sculpt this model. Candidate hash verified
equal to rounds/stage-3.gltf (md5 match) before judging. Own facade-facing
z-buffer renders at az 0/90/180/270 in cache-newport-1/judge-renders/judge-07000125.png,
checked against README, nomination Section 7 text and digitized photos where present.

## Final scores
- massing: 3.0
- openings: 3.5
- features: 3.0
- materials: 3.0
- footprint: 2.5
- mean: 3.00

## Verdict
fail

## Largest discrepancy
Detached black shard below NE ell (az0) and floating base/chimney fragments (az90/270); ell roofs overlap messily and NE ell reads tower-like.

## footprintProblem
one-of-several

## Identity
Assumptive identity NOT proven: score 24.3, nearest 15.7 m, E-W rectangle matching 41x30 ft main block with ells merged/compressed into 150.7 m2 rectangle; museum outbuildings unmodelled. Photos PDF not digitized — text only.

## Justification
South 4-bay front, centre door/transom, centre chimney, side gable, three chimneys present. Second-storey windows not distinctly shorter/close to eaves; south clapboard vs shingle elsewhere not differentiated; chimneys black not brick, base near-black.

## Fix list
- Remove detached shard/fragments
- Rebuild ell massing/roof junctions at documented lower ridges within footprint
- Brick chimneys, lighter rubblestone, south clapboard distinction; verify identity

## Independent re-judge — stage-5

Independent depth-2 re-judge; did not sculpt/fix this model. Candidate verified
equal to rounds/stage-5.gltf, sha256 prefix 430bdf23. Own facade-facing
renders az0/90/180/270 in cache-newport-1/judge-renders/rejudge5-07000125.png
(stage-3 comparison rejudge5-07000125-stage3.png), checked against JUDGE history,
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
Identity still assumptive (one-of-several, ells compressed into simplified rectangular footprint); geometry fixes do not resolve it.

### footprintProblem
one-of-several

### Identity
Assumptive identity NOT proven, unchanged: score 24.3, nearest 15.7 m, E-W rectangle matching 41x30 ft main block with ells merged/compressed; museum outbuildings unmodelled. Photos not digitized, text only.

### Justification
Own az0/90/180/270 renders (rejudge5-07000125.png) vs stage-3: detached black shard below NE ell and floating base/chimney fragments gone (az0/90 clean); ells rebuilt overlapping main walls with clean roof intersections at lower ridges (N ell ridge 5.5 m, NE ell widened, ridge 6.5 m, no longer tower-like); three chimneys brick-red, base lighter rubblestone, south clapboard paler than shingle elsewhere, second-storey windows shorter and close to eaves. Apparent gap under recessed north wall az180 is orthographic depth offset with no ground plane, also present stage-3, not a hole. No regression vs stage-3.

### Fix list
- Verify identity against imagery/address before any publishable claim; keep held assumptive
- No further geometry fix required for stage-5 claims
