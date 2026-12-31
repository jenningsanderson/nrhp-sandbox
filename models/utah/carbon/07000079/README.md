---
nrhp_ref: 07000079
name: Verde Homestead
state: utah
county: carbon
city: Helper
address: 233 200 East
gers_id: b0ca71cf-16f3-4809-bdbe-6c051adaecfe
overture_version: 1
status: held
lon: -110.85105
lat: 39.684846
eave_height_m: 3.7
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000079
anchor:
  lon: -110.85105
  lat: 39.684846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007095271076b65bc09291b3b0a7d743407095271076b65bc0503a9160aad74340f20baf2479b65bc0503a9160aad74340f20baf2479b65bc09291b3b0a7d743407095271076b65bc09291b3b0a7d74340
  bbox:
  - -110.851144
  - 39.684805
  - -110.850956
  - 39.684887
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 07000079 — Verde Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1907 single-story buff-brick gable-end side-passage house on raised coursed-rubble sandstone foundation; long rectangular form recessing east from street, gable perpendicular to street; asymmetrical west facade with recessed porch/entry in corner notch and projecting semi-octagonal bay under pedimented gable, shingled gable with central attic window, 1/1 double-hung windows. Photos pp.1-4 viewed.

## Match decision

Top candidate, 8.1 m, score 31.9, 146 m2 16.1x9.1 m E-W rectangle east of NRHP point: size/orientation converge with side-passage house (west facade to 200 East, long axis east). Nearest <=25 m rule; margin over next (5.9) large.
Anchor = footprint ring vertex-mean (-110.85105, 39.684846), never the NRHP
point [-110.85121730899999, 39.68480576800005]. Footprint 146.0 m2, dist 8.1 m,
score 31.9, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.1 m. Eave 3.7/ridge 6.1 m from photo proportion (1 story on raised foundation); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: enlarged semi-octagonal bay glazing (3 faces), deepened porch columns/rail/steps, regular side 1/1 windows, warm buff brick, coursed-rubble foundation band. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 07000079 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: West bay/porch read too small and side 1/1 window rhythm is sparse versus the photo's prominent semi-octagonal bay and recessed porch.
footprintProblem: none

Fix instructions: Enlarge/whiten bay glazing, deepen porch notch with columns/rail and steps, add regular side double-hung windows, warm buff-brick tone and coursed-rubble foundation band.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Semi-octagonal bay and recessed porch remain small on the west front versus the photo; side windows now regular but bay glazing/porch depth still under-read.
footprintProblem: none
Regression check: Improved vs stage-3 (denser regular side windows, foundation band, darker glass); no irregular/overlapping openings or silhouette regression.
