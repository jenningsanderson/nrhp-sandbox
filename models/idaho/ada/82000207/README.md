---
nrhp_ref: '82000207'
name: Haines, John, House
state: idaho
county: ada
city: Boise
address: 919 W. Hays St.
gers_id: 1f90e9f5-fa70-4a9e-a384-a79eba1304db
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.200668275
lat: 43.62184815
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000207
sculpt: sculpt.py
anchor:
  lon: -116.200668275
  lat: 43.62184815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001a14cd03d80c5dc08497851b95cf4540ab7b6473d50c5dc07c0a25389acf4540dfb6007ed70c5dc07abc35559ccf45409c31cc09da0c5dc08349963897cf45401a14cd03d80c5dc08497851b95cf4540
  bbox:
  - -116.200808
  - 43.6217379
  - -116.200528
  - 43.6219584
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000207 — Haines, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-and-a-half Queen Anne-classical...full cross-facade porch, first story stone, flared shingled second, attic turret caps and gables...entrance left of center, Doric columns paired center trebled corners...offset pair of front gables...square corner turrets with finials...west two-story bay". Photo (caption in PDF).

## Match decision

Chosen 1f90e9f5 v2 dist9.5 area262m2, 12.7x21.4m on NW corner side; d20d8f1c/946ca431 lie SE across Hays, rejected. Depth merges rear porch/appendages, hence too-big; house inset at front with plinth.
Anchor = footprint ring vertex-mean (-116.200668275, 43.62184815), never the NRHP point
(-116.20041776299996, 43.62192375300003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.6 m / total 10.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.55, 0.45, 1], roof [0.34, 0.32, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Turret/gable interplay simplified; rear sleeping porch compressed.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: depth merges rear appendages; square corner turrets, offset front gables and full cross-facade porch are muddled
footprintProblem: too-big

Two-and-a-half-story massing and a columned porch are recognisable. The first story reads near-black rather than stone, the flared shingled second story is plain tan, turret/gable interplay and paired/trebled columns are lost, and the too-big footprint caps the verdict.

Fix round (stage-5, one round, scores/verdict unchanged): first story now stone (ashlar wall, no longer near-black), flared shingled second/gables/turrets mid-tone shingle; gable/hip pitches steepened to total height; turret windows + finials; paired centre / trebled corner porch columns; porch pulled inside outline. Too-big cap remains as judged. Plinth cap clipped.

## Re-judge (stage-5)

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: offset front gables, square corner turrets and full cross-facade porch remain muddled, with shingled upper merging into roof
footprintProblem: too-big

Candidate byte-identical to stage-5. Stone first story, shingle-tone flared second/gables/turrets, turret windows/finials and paired-centre/trebled-corner columns verified, porch inside outline; too-big footprint caps the verdict at HELD.
