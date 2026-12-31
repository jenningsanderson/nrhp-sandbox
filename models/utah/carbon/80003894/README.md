---
nrhp_ref: 80003894
name: Millarich, Martin, Hall
state: utah
county: carbon
city: Spring Glen
address: Main St.
gers_id: 6522c921-4f1b-4065-9c8c-7d7f1661fd1a
overture_version: 1
status: held
lon: -110.85403001666667
lat: 39.66338631666667
eave_height_m: 4.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003894
anchor:
  lon: -110.85403001666667
  lat: 39.66338631666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b1db0cdca6b65bc012178046e9d443407b3b78dca6b65bc0fe43faedebd44340325294f0a9b65bc0fe43faedebd44340325294f0a9b65bc077103b53e8d4434045acb47ba8b65bc0e2506452e8d4434045acb47ba8b65bc012178046e9d44340b1db0cdca6b65bc012178046e9d44340
  bbox:
  - -110.8541223
  - 39.6633399
  - -110.8539343
  - 39.66345
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 80003894 — Millarich, Martin, Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Rectangular brick Slovenian National Home/Millarich Hall, flat roof, front (east) corners projecting ~1 ft above roofline, ornamental brick rectangle at top of front facade, originally two display windows + central door with 12 transoms (later altered: door left, two small windows right). Photos pp.1-6 viewed: tall single-story brick hall, parapet, sign band.

## Match decision

Top candidate score 39.5, 0.5 m, 168.7 m2; margin large. Confident.
Anchor = footprint ring vertex-mean (-110.85403001666667, 39.66338631666667), never the NRHP
point [-110.85394487499997, 39.663364665000074]. Footprint 168.7 m2, dist 0.5 m,
score 39.5, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 4.6 m, total 5.0 m. Parapet 4.6/total 5.0 m tall single story from photos; Overture height 4.02 m close.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: flat roof behind parapet (parapet walls all sides, no hip/pyramid), projecting front corner piers raised, ornamental brick rectangle/sign band outlined, two display windows + central door with transoms enlarged, red-brown brick. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 80003894 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 2/2/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: Flat roof is modelled as a broad pyramid/hip and front display-window/door composition is garbled.
footprintProblem: none

Fix instructions: Flatten roof behind parapet with projecting front corner piers, ornamental brick rectangle/sign band, two display windows + central door with transoms (or documented altered door-left), red-brown brick.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Flat parapet now correct, but front display windows/central door render garbled and corner piers/sign band are token; brick reads beige not red-brown.
footprintProblem: none
Regression check: Improved vs stage-3 (pyramid roof removed); display-window geometry is the remaining defect, side rhythm regular.
