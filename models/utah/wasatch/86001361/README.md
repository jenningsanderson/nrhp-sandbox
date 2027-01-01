---
nrhp_ref: 86001361
name: Bonner, William, House
state: utah
county: wasatch
city: Midway
address: 110 E. Main
gers_id: c47f9df3-b4e3-40a0-97d9-d9cac4791d1d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.469858675
lat: 40.51186665
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001361
anchor:
  lon: -111.469858675
  lat: 40.51186665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005cf9d11511de5bc003f0aa6285414440f1b8a81611de5bc09d0a5d2e87414440e48eed6b13de5bc0dfcbd82b87414440bb0f406a13de5bc0ce3e45c483414440ebc48abf12de5bc063fe1bc58341444020651fbf12de5bc0101a660d83414440c290306711de5bc03a99130f8341444021b0726811de5bc003f0aa62854144405cf9d11511de5bc003f0aa6285414440
  bbox:
  - -111.4699354
  - 40.5118119
  - -111.4697928
  - 40.5119379
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001361 — Bonner, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1877 William Bonner House, John Watkins: 1.5-story brick cross-wing L-plan, forward projecting gable intersected by side wing, central hall, rear kitchen ell, scroll-cut bargeboards and small dormer on north front of side wing, decorative round-arch paired windows on principal gables at ground and upper levels, front/side porches with classical posts, brick painted dark red, white cut-sandstone quoins; barn and stone granary outbuildings NOT modelled. Photos p.1 viewed (northwest corner). Section 7 read. Front modelled south to Main St; orientation inference labelled.

## Match decision

Top candidate score 34.5 but margin only 2.1 over 59 m2 outbuilding candidate; house-size convergence (146 m2) over barn/granary-scale traces. Identity held (small margin).
Anchor = footprint ring vertex-mean (-111.469858675, 40.51186665),
never the NRHP point [-111.46980988699994, 40.511762314000066]. Footprint 146.1 m2,
dist 5.5 m, score 34.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.2 m. Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Removed overlapping-window regression: paired round-arch windows now clean at both levels (single arch replaced, duplicate pair deleted); side porch given deck, classical posts with capitals and rail; bay added on east wing clear of porches. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 86001361 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Cross-wing form reads but paired round-arch upper windows overlap the single arch window (irregular regression) and side porch is a floating canopy; no bay/porch hierarchy as photographed.
footprintProblem: unsure-match

Fix instructions: Remove overlapping window, place paired round-arch windows cleanly at both levels, support front/side porches with classical posts.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Paired round-arch windows are now clean at both levels and side porch has deck/posts; bay/porch hierarchy still muted vs photo.
footprintProblem: unsure-match
Regression check: Overlap regression fixed; windows regular; no floating canopy; silhouette acceptable.
Justification: Brick palette correct; small-margin trace identity unproven in cache, HELD.
