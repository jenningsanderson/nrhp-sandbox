---
nrhp_ref: '72001260'
name: Benson Mill
state: utah
county: tooele
city: Mills Junction
address: SW of Mills Junction on UT 138
gers_id: 20be2d9b-cd55-4eb2-bd43-6e00a50ec40f
overture_version: 4
status: held
lon: -112.29724482000002
lat: 40.65077402
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001260
anchor:
  lon: -112.29724482000002
  lat: 40.65077402
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000af33cf5b06135cc081f6d9b7495344408d7a2d8d04135cc097d013854c53444039d55a9805135cc0020b05114e5344409262dbfd05135cc0a8bf03a84e534440b51b7dcc07135cc092e5c9da4b534440af33cf5b06135cc081f6d9b749534440
  bbox:
  - -112.297351
  - 40.6506872
  - -112.2971528
  - 40.6508379
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 72001260 — Benson Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Benson Grist Mill: weathered wood-frame 2.5-story gable mill, gable facade paired windows + large central door, shed-roof additions flanking front, exposed framing/vertical boards, stream foreground. Photo viewed (1970, deteriorated); nomination text OCR poor, description from photo + named footprint.

## Match decision

Score 109.6 point-in named 'Benson Grist Mill', 137.3m2; strong match. Twin Springs Mill candidate separate, not used.
Anchor = footprint ring vertex-mean (-112.29724482000002, 40.65077402), never the NRHP point [-112.29717039499997, 40.65077706400007].
Footprint 137.3 m2, dist 0.0 m, score 109.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Benson Grist Mill'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.6 m. Eave 6.8m, ridge 9.6 from photo; Overture ML 4.2 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Weathered wood tone with vertical-board framing + horizontal girts, enlarged gable paired windows/central door, flanking shed roofs strengthened, chimney seated.

## Judge reviews

# Independent judge — 72001260 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: 2.5-story mill and shed additions read, but weathered vertical-board/exposed framing reads smooth beige and gable paired windows/large door are small.
footprintProblem: none

Fix instructions: Weathered wood tone with vertical board banding, enlarge gable paired windows/central door, flanking shed roofs and exposed framing.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: 2.5-story mill/shed additions/central door read but vertical-board framing smooth and gable windows bowtie/small
footprintProblem: none
Regression check / justification: Regression: bowtie windows, chimney seated, shed roofs grounded, silhouette ok. Openings below bar.
