---
nrhp_ref: '68000005'
name: Vernon House
state: rhode-island
county: Newport
city: Newport
address: 46 Clarke St.
gers_id: b2534a5e-e3fd-4c7d-bf42-299c064f9b56
overture_version: 2
status: finished
lon: -71.3132952
lat: 41.4885234
eave_height_m: 7.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000005.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000005.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000005
sculpt: sculpt.py
anchor:
  lon: -71.3132952
  lat: 41.4885234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005fc65e390cd451c06661f48189be4440e7a095c50ed451c055f6025889be4440c30fcea70ed451c0b6f63e5585be44403b35971b0cd451c0c861307f85be4440ee693d320cd451c0de978e9488be444000a71c380cd451c07e75b05989be44405fc65e390cd451c06661f48189be4440
  bbox:
  - -71.3134016
  - 41.488444
  - -71.313239
  - 41.4885714
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: 0511d4dc-6a03-47ab-ad1b-38e8f9d36cf9
  rejudge_agent: c231b3f6-3748-4bb8-9044-2e8ac061c311
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000005 — Vernon House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'two story frame building with a low hipped roof surmounted by a balustraded walk'; 'three dormers on the front facade are topped by segmental pediments; two dormers on each' side; rusticated woodblock walls, beltcourse, plain Doric pilasters, rear round-headed stair window. Photos: west front 5 bays offset door, segmental dormers, chimneys, pale rusticated siding.

## Match decision

confident score 144.5 point-in-footprint name-exact 'Vernon House', area 173.6 m2.
Chosen GERS b2534a5e-e3fd-4c7d-bf42-299c064f9b56 (Overture version 2, release 2026-12-16.0),
score 144.5, dist 0.0 m, area 173.6 m2,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.98 of footprint', "name-sim 1.00 'Vernon House'"], Overture name 'Vernon House'.
Anchor = footprint ring vertex-mean (-71.31329523, 41.48852342), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 7.6 m, total 10.0 m — 2-story Georgian mansion, low hip roof + dormers; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Stage-5 fix (judge 3.20 HELD)
Undocumented blank pyramid-roofed side block removed: documented house is the
square main block (HABS 42x40 ft, five-bay west front, four bays deep), now
modelled 12.2x12.8 m centred on the footprint; the footprint notch is not a
building block. Front door offset to the second bay (photo/judge) with Doric
frontispiece/columns/steps; 4-bay north/south sides; 3 rear dormers added
(triangular ends + segmental centre, nomination) plus rear door and
round-headed stair window; horizontal rustication courses + ashlar texture,
modillion brackets, corner pilasters only. Candidate = `rounds/stage-5.gltf`,
md5 0928c623a440dbcc1737f56b6b5217e2, standalone exit 0, renders verified
(no blank block, rear dormers/stair window legible). Awaiting re-judge, held.

## Judge reviews

# JUDGE — 68000005 Vernon House (Newport tranche N3, independent judge)

Final scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Blank pyramid-roofed side block with no openings, and front door centred where photo/nomination place it offset; rear dormers missing.
footprintProblem: none

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/68000005-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity confident: name-exact, point-in-footprint, 173.6 m2. Candidate hash = rounds/stage-3.gltf (md5 6637576d...).
Massing/roof 3: 2-storey block, low hipped roof, balustraded walk and chimneys right; an attached blank block with pyramid roof on one side (az0/180) is not in the nomination/photos and reads as invented massing.
Openings/bays 3: front 5 bays and 3 dormers, but door centred (photo: offset, second bay from left), side elevations 3 bays vs photo's 4, rear round-headed stair window present but rear dormers (3 documented) absent.
Features 3: dormers present front/ends but segmental/triangular pediment distinction not legible; Doric door frontispiece only a slab; rustication renders as framed panels rather than horizontal woodblock courses.
Materials 3.5: pale rusticated siding, white trim, dark roof explicit and plausible.
Footprint fit 3.5: main block fits footprint; side block appears footprint-driven but undocumented — needs evidence or removal.
Stage-5 fix list: (1) justify or remove/window the blank side block; (2) offset front door to documented bay, 4-bay sides; (3) add 3 rear dormers with correct pediments; (4) horizontal rustication courses instead of panels.

## Independent re-judge — stage-5 (stage-3 rematch for Touro)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Windows and dormers are oversized and dormer segmental-vs-triangular pediment distinction is barely legible; siding reads darker tan than pale rusticated photo.
footprintProblem: none

Candidate = rounds/stage-5.gltf (stage-5), md5 0928c623a440dbcc1737f56b6b5217e2, hash-equal verified.
Method: candidate md5 verified hash-equal to claimed round; README evidence/match read; nomination Section 7 text + photos in cache-newport-3 read/viewed; own C z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge-renders/68000005-rejudge.jpg) compared with photos/text. Judge did not sculpt these models. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity confident name-exact/point-in-footprint, footprint ~176 m2.
Massing/roof 3.5: documented square main block 12.2x12.8 m (HABS 42x40 ft) centred on footprint, blank side block removed, low hip roof, balustraded walk, two chimneys.
Openings/bays 3.5: 5-bay west front with door offset to second bay, 4-bay north/south sides, rear door with round-headed stair window above, dormers front 3 / ends 2 / rear 3.
Features 3.5: horizontal rustication courses, beltcourse, Doric frontispiece with columns/steps, modillion brackets, corner pilasters; frontispiece still slab-like.
Materials 3.5: rusticated siding/white trim/dark roof explicit, colour a shade dark.
Footprint fit 3.5: square block fits footprint, undocumented notch not modelled as a block.
