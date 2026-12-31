---
nrhp_ref: '66000019'
name: Brick Market
state: rhode-island
county: Newport
city: Newport
address: Thames St. & Washington Sq.
gers_id: f9291090-c4a9-4572-a0e6-0592585c1e3b
overture_version: 3
status: finished
lon: -71.3154157
lat: 41.4899101
eave_height_m: 10.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000019
sculpt: sculpt.py
anchor:
  lon: -71.3154157
  lat: 41.4899101
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004eb857e62dd451c06d0ec63eb7be44405efd33de31d451c0e4a08499b6be44400ababda431d451c07a6ccb80b3be4440fa74e1ac2dd451c003da0c26b4be44404eb857e62dd451c06d0ec63eb7be4440
  bbox:
  - -71.3155437
  - 41.489853
  - -71.3152878
  - 41.4899672
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: 0511d4dc-6a03-47ab-ad1b-38e8f9d36cf9
  rejudge_agent: c231b3f6-3748-4bb8-9044-2e8ac061c311
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000019 — Brick Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'three-story brick building with a low hipped roof'; 'first story is treated as an arcaded basement'; upper stories 'united by giant Ionic pilasters'; 'modillioned cornice with deep frieze'; alternating triangular/segmental pediments on second-story windows. Photos: south elevation 7-bay arcade, white pilasters, pedimented windows, low hip roof, end chimney.

## Match decision

confident score 118.8, point-in-footprint, polygon-overlap 0.96, area 210.8 m2 (20.3x10.5 m plan matches 1761 market block).
Chosen GERS f9291090-c4a9-4572-a0e6-0592585c1e3b (Overture version 3, release 2026-12-16.0),
score 118.8, dist 0.0 m, area 210.8 m2,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.96 of footprint'], Overture name None.
Anchor = footprint ring vertex-mean (-71.31541575, 41.48991010), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 10.6 m, total 12.4 m — 3 stories from nomination/photo; Overture h5.5 rejected as too low.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Stage-5 fix (judge 3.50 HELD, openings 2.5)
Giant Ionic pilasters moved from upper-window centres to between-window
positions (doubled at corners, capitals added) so 2nd/3rd-storey windows show
full width; alternating triangular/segmental pediments added over every
2nd-storey window (long facades + ends); cornice/frieze deepened with
modillion brackets. Candidate = `rounds/stage-5.gltf`, md5 65f75cf4186af439d112e524a45fb8d6,
standalone exit 0, facade renders verified (pilasters between windows,
pediments legible). Awaiting independent re-judge; held, publishable false.

## Judge reviews

# JUDGE — 66000019 Brick Market (Newport tranche N3, independent judge)

Final scores: 4/2.5/3/4/4 = 3.50
Verdict: HELD
Largest discrepancy: Giant Ionic pilasters sit on the upper-window centres of both long facades, reducing the windows to slits; alternating triangular/segmental pediments absent.
footprintProblem: none

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/66000019-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity confident: point-in-footprint, 20x11 m plan matches the 1761 market block (lot 33x66 ft in nomination). Candidate hash = rounds/stage-3.gltf (md5 fbeba5ae...).
Massing/roof 4: 3-storey block, low hipped roof, end chimney, arcaded basement storey all read correctly from every azimuth.
Openings/bays 2.5: 7-bay arcade on both long sides and 3-bay ends are right, but on the long facades the white pilasters overlap the 2nd/3rd-storey window centres so windows render as thin slits at pilaster edges (ends, where pilasters fall between windows, look correct). Window regularity therefore fails on the principal elevations.
Features 3: arcaded basement, beltcourse at arch springing, giant pilasters and cornice band present; alternating triangular/segmental pediments over 2nd-storey windows (nomination + photos) missing, modillioned deep frieze only a plain band.
Materials 4: explicit brick red-brown, white trim/pilasters, dark roof/glazing — matches photos.
Footprint fit 4: model plan ~22x13 m incl. pilasters/eaves vs 210.8 m2 footprint; slight overhang, identity not in doubt.
Stage-5 fix list: (1) shift long-facade pilasters to between-window positions (doubled at corners per nomination) so full window widths show; (2) add alternating triangular/segmental pediments to 2nd-storey windows; (3) deepen cornice/frieze band.

## Independent re-judge — stage-5 (stage-3 rematch for Touro)

Re-judge scores: 4/3.5/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Segmental pediments read as flat slabs and giant pilasters are over-wide/pale, though now correctly between windows; upper windows taller than photo proportions.
footprintProblem: none

Candidate = rounds/stage-5.gltf (stage-5), md5 65f75cf4186af439d112e524a45fb8d6, hash-equal verified.
Method: candidate md5 verified hash-equal to claimed round; README evidence/match read; nomination Section 7 text + photos in cache-newport-3 read/viewed; own C z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge-renders/66000019-rejudge.jpg) compared with photos/text. Judge did not sculpt these models. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity confident: point-in-footprint, footprint 20.3x10.5 m / ~213 m2 matches market block; model walls 20.2x10.4 m.
Massing/roof 4: 3-storey block, arcaded basement, low hip roof, end chimney.
Openings/bays 3.5: 7-bay long facades and 3-bay ends, full-width 2nd/3rd-storey windows now clear of pilasters; window proportions tall and segmental pediments weak.
Features 3.5: giant Ionic pilasters between windows, doubled at corners with capitals, alternating triangular/segmental pediments over every 2nd-storey window, deepened cornice/frieze with modillion brackets.
Materials 4: brick red-brown, white trim/pilasters, dark roof/glazing as photos.
Footprint fit 4: walls on footprint; pilaster/eave overhang only.
