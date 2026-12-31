---
nrhp_ref: '95001433'
name: Johnson, Alex and Mary Alice, House
state: utah
county: tooele
city: Grantsville
address: 5 W. Main St.
gers_id: b46717c9-c564-40f4-a498-7485f7ff87aa
overture_version: 2
status: held
lon: -112.46413907499999
lat: 40.5995644
eave_height_m: 5.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001433
anchor:
  lon: -112.46413907499999
  lat: 40.5995644
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000098ca9184b31d5cc044842458c14c44409d537f73b51d5cc09d876e51c14c44401aba7e66b51d5cc0ed5003bcbb4c44406313f472b31d5cc047544db5bb4c444098ca9184b31d5cc044842458c14c4440
  bbox:
  - -112.4641999
  - 40.5994784
  - -112.4640777
  - 40.5996504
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

# 95001433 — Johnson, Alex and Mary Alice, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1900 1.5-story brick Queen Anne crosswing with square tower at wing intersection, round-arch tower windows brick voussoirs, paired windows four gable ends + two dormers, dentil cornice house+tower, octagonal shingle lozenge gable trim, east porch, rear porch replaced concrete/metal columns. Photos viewed: tower pyramidal roof, wrap porch, gables.

## Match decision

Score 40.4 named 'Alex and Mary Alice Johnson House', 18.6m, 189.6m2; strong match. Johnson Hall dup candidate rejected (separate record north).
Anchor = footprint ring vertex-mean (-112.46413907499999, 40.5995644), never the NRHP point [-112.46393981199998, 40.59974028000005].
Footprint 189.6 m2, dist 18.6 m, score 40.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Alex and Mary Alice Johnson House'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.6 m, total 10.2 m. Eave 5.6m, ridge 8.4, tower 10.2 from photos; Overture ML 5.2 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Square tower raised/enlarged at crosswing intersection with pyramidal roof + round-arch windows all faces, east/wrap porch with rail, paired windows in four gable ends, two extra dormers, dentil/brick trim, chimney seated.

## Judge reviews

# Independent judge — 95001433 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Square tower/pyramidal roof at crosswing intersection does not read as the identity feature; wrap porch, dormers, paired gable windows and dentil/lozenge trim are weak.
footprintProblem: none

Fix instructions: Raise square tower with pyramidal roof and round-arch windows, east/wrap porch with rail, paired windows in four gable ends, two dormers and brick/dentil trim.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Square tower/pyramidal roof still not identity-dominant; opposite elevation blank, paired gable windows weak
footprintProblem: none
Regression check / justification: Regression: bowtie windows, porch grounded, dormer overlaps. Openings below bar.
