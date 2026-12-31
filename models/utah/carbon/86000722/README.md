---
nrhp_ref: 86000722
name: Loofbourow, James W. and Mary K., House
state: utah
county: carbon
city: Price
address: 187 N. One Hundred E
gers_id: e2974bfd-8873-4831-8db0-e4a698e78783
overture_version: 5
status: held
lon: -110.80967089999999
lat: 39.6021975
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000722
anchor:
  lon: -110.80967089999999
  lat: 39.6021975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d10d034ccfb35bc0fb96395d16cd43401cf5c6ffd3b35bc0fb96395d16cd43401cf5c6ffd3b35bc0a9a44e4013cd4340d10d034ccfb35bc0a9a44e4013cd4340d10d034ccfb35bc0fb96395d16cd4340
  bbox:
  - -110.8098144
  - 39.60215
  - -110.8095274
  - 39.602245
publishable: false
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

# 86000722 — Loofbourow, James W. and Mary K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1911 two-story frame house, hip roof with flared eaves/wide overhangs, concrete foundation, projecting front (east) bay with hip roof, two large hip-roof porches (south + east front) with short paired columns, leaded diamond glass, corbeled brick chimneys, north dining bay, 1983 rear 1.5-story addition with garage (in footprint, modelled as rear volume). Photos pp.1-4 viewed.

## Match decision

Top/nearest candidate score 32.8, 7.2 m, 258.5 m2 24.6x10.5 m incl rear addition; margin over next 8.3. Accept nearest <=25 m.
Anchor = footprint ring vertex-mean (-110.80967089999999, 39.6021975), never the NRHP
point [-110.80946243999995, 39.60220953600003]. Footprint 258.5 m2, dist 7.2 m,
score 32.8, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.8 m. Eave 6.2/hip top 8.8 m from photos; Overture height 4.77 m ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: east bay projected/enlarged with own hip roof and 3-face glazing, south+east porches enlarged with paired columns/rails/steps, leaded/diamond windows (disc+rect), corbeled chimneys enlarged, north dining bay added, rear addition/garage volume separated by band. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 86000722 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: East front bay and paired-column porches are undersized and openings sparse; long roof plane swamps the two-story frame house.
footprintProblem: none

Fix instructions: Project east bay with own hip roof, enlarge south+east porches with short paired columns, add leaded/diamond windows, corbeled chimneys, north dining bay; separate rear addition/garage volume.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: East bay and south/east porches now present but undersized under a long dominant roof plane; paired columns and leaded windows barely read.
footprintProblem: none
Regression check: Improved vs stage-3 (bay/porch glazing, rear volume separated); no irregular openings or silhouette regression.
