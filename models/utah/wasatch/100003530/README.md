---
nrhp_ref: 100003530
name: Hancock, Levi and Ellen O'Neil, House
state: utah
county: wasatch
city: Midway
address: 304 East 100 North
gers_id: 5b1d5145-e228-4746-9291-63f3e457d9ff
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.465659075
lat: 40.5134465625
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003530
anchor:
  lon: -111.465659075
  lat: 40.5134465625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000038f988f3cbdd5bc07d9b59a6ba41444055c1a8a4cedd5bc0ac1ff69dba414440968224a2cedd5bc0244223d8b8414440fc1c1f2dcedd5bc04ec1d0d9b8414440145fed28cedd5bc01aa0d91ab6414440209d15acccdd5bc0971de21fb6414440085b47b0ccdd5bc0367f02deb84144407aba04f1cbdd5bc0f5bd86e0b841444038f988f3cbdd5bc07d9b59a6ba414440
  bbox:
  - -111.4657375
  - 40.5133699
  - -111.4655726
  - 40.5135086
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003530 — Hancock, Levi and Ellen O'Neil, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Photos PDF not digitized (placeholder image); exterior evidence from Text PDF Section 7/figures. No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1882 two-story Late Victorian Italianate cross-wing, regularly coursed pot-rock walls, hipped cross-wing roof, three bays, two-story bay window on west side, T-plan original house (top of T north) plus incorporated root cellar and modern connector; modern garage/studio and shed south NOT modelled. Photos PDF not digitized; Section 7, sketch plans and ca.1890 photo in Text PDF viewed.

## Match decision

REASSIGNED: top 428557f1 (108.6 m2 plain 13x8 m rectangle, score 39.5) rejected as modern garage/studio south of house (Section 7/aerial); chosen 5b1d5145 (154.3 m2 T/L outline, 14.2 m, score 25.8) shape-convergent with T-plan + root cellar/connector, <=25 m rule. Identity held (reassignment).
Anchor = footprint ring vertex-mean (-111.465659075, 40.5134465625),
never the NRHP point [-111.46553599999999, 40.51327100000003]. Footprint 154.3 m2,
dist 14.2 m, score 25.8, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4/ridge 9.2 m two-story Italianate proportion from ca.1890 photo; no Overture height on chosen trace.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Glazed west bay in two tiers on three chords, differentiated connector/root-cellar wing (stone band, cellar door, regular side windows), Italianate brackets/cornice, darker coursed pot-rock wall tone. Trace identity remains held (cannot re-verify from cache). FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 100003530 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: T-plan and two-storey west bay mass are present but bay cylinder is unglazed and connector/root-cellar wing is a blank block; Italianate detail is absent.
footprintProblem: unsure-match

Fix instructions: Glaze bay in two tiers, differentiate root cellar/connector, add Italianate cornice/brackets and coursed pot-rock tone; confirm reassigned T trace.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: T-plan and west bay read, but bay glazing is diamond-like and connector/root-cellar wing is a blank block vs ca.1890 photo/Section 7.
footprintProblem: unsure-match
Regression check: Some windows render as irregular diamonds; no floating features; roof/wall overlaps at bay.
Justification: Coursed pot-rock palette in sculpt.py; reassigned trace identity unproven in cache, so HELD despite borderline scores.
