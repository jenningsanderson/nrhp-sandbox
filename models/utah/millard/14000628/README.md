---
nrhp_ref: '14000628'
name: Princess Recreation Hall, The-Lynndyl LDS Meetinghouse
state: utah
county: millard
city: Lynndyl
address: 98 E. Center St.
gers_id: 6bdc84a4-5e11-4dee-99d8-cede02efd392
overture_version: 5
status: held
lon: -112.37406687000001
lat: 39.518962970000004
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000628
anchor:
  lon: -112.37406687000001
  lat: 39.518962970000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005ccd959cee175cc0d72f7d5468c24340a4930090ee175cc08f2ad4e473c24340d8a08a76f0175cc0f4650eee73c24340c05ebc7af0175cc0086ddedd6fc2434042efe8daf2175cc0086ddedd6fc24340604dafdef2175cc08d710f536cc243406d2fb319f1175cc052b5824b6cc24340378f1e1af1175cc029e0e8746ac2434079985187f0175cc0be9fbf756ac2434097f6178bf0175cc0a7abe05c68c243405ccd959cee175cc0d72f7d5468c24340
  bbox:
  - -112.3741986
  - 39.5188089
  - -112.3739357
  - 39.5191629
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

# 14000628 — Princess Recreation Hall, The-Lynndyl LDS Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1914 wood-frame recreation hall/gym + 1936-38 LDS meetinghouse addition, stucco finish, L plan, north facade gable end of gym + side of perpendicular wing, 6/6 double-hung windows, vestibule double doors north and west, tall brick chimney at wing junction, decorative eaves. NPS Text Sec.7 + embedded photos viewed.

## Match decision

Point-in-footprint score 90, 558.7m2; strong match (trace includes both wings).
Anchor = footprint ring vertex-mean (-112.37406687000001, 39.518962970000004), never the NRHP point [-112.37400999999994, 39.51898500000004].
Footprint 558.7 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.0 m, total 8.0 m. Eave 5.0m, ridge 8.0 gym from photos; Overture ML 3.7 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Regular 6/6 double-hung bays filled in on both wings, north/west vestibule double doors enlarged, decorative eave brackets + stucco trim band.

## Judge reviews

# Independent judge — 14000628 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: L-plan gym/meetinghouse mass and junction chimney read, but 6/6 window rhythm is sparse and north/west vestibule doors/decorative eaves under-read.
footprintProblem: none

Fix instructions: Add regular 6/6 double-hung bays on both wings, vestibule double doors north and west, decorative eaves and stucco trim.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Long elevations near-blank; 6/6 rhythm and vestibule doors/decorative eaves under-read
footprintProblem: none
Regression check / justification: Regression: bowtie windows, white roof-triangle overlap, L silhouette ok, no float. Openings below bar.
