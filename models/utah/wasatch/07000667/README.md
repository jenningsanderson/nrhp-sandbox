---
nrhp_ref: 1835447
name: Wilson House and Farmstead
state: utah
county: wasatch
city: Midway
address: 94 E. 250 North
gers_id: a83de61c-5ad7-4c6a-804e-c416b0a76511
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.471290625
lat: 40.51776805
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000667.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000667.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000667
anchor:
  lon: -111.471290625
  lat: 40.51776805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000124e4cd2bde5bc04e7ff623454244402cc0d2542ade5bc08a5b60ea42424440c2d0347227de5bc0056b9c4d474244406294b1eb28de5bc0f20de088494244400124e4cd2bde5bc04e7ff62345424440
  bbox:
  - -111.4714236
  - 40.5176671
  - -111.4711576
  - 40.5178691
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000667 — Wilson House and Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1894 1.5-story Victorian brick cross-wing cottage, 1915 bungalow remodel: wide simple gable with one secondary gable, seamed metal roof, pot-rock foundation painted red, 1/1 double-hung main windows, three-part upper windows in wide north/south gables, Queen Anne window in smaller east gable, two rebuilt chimneys, enclosed rear porch; stone granary and wagon shed are separate contributing outbuildings, NOT modelled. Photos p.1 viewed (north front, full-width porch on posts). Section 7 read.

## Match decision

Top candidate score 37.4, margin 9.6, 224.7 m2 south of NRHP point (house faces north to 250 North, yard north/pasture south); rotated parallelogram ML trace, identity held. Next candidate north across street rejected as neighbour.
Anchor = footprint ring vertex-mean (-111.471290625, 40.51776805),
never the NRHP point [-111.47126944799999, 40.51788240500008]. Footprint 224.7 m2,
dist 2.6 m, score 37.4, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.4 m. Eave 3.6/ridge 6.4 m from photo proportion 1.5 story + porch; Overture height 4.23 m is ML roof mean, not eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Shrank model to house-only volume inside the long trace; dominant cross gable with three-part windows in its gable wall (removed roof-plane windows), full-width open north porch on columns, red pot-rock foundation band. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 07000667 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Long rotated-parallelogram trace makes a low, over-long block; cross-wing/secondary gable and full-width north porch barely read, upper three-part windows sit in the roof plane.
footprintProblem: unsure-match

Fix instructions: Verify/shrink to house-only footprint, make cross gable and north porch dominant, move three-part/Queen Anne windows into gable walls, red pot-rock foundation band.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Render is a low over-long block under an oversize metal roof; cross-wing, three-part gable windows and full-width north porch barely read vs photo.
footprintProblem: unsure-match
Regression check: Windows regular, no floating features; silhouette too low/long, roof planes overlap secondary gable.
Justification: Brick palette/red foundation in sculpt.py, but identity of rotated ML trace unproven in cache; stage-5 shrink did not restore cottage proportions.
