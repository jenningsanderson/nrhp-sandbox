---
nrhp_ref: '100012012'
name: Clover Ward LDS Meetinghouse
state: utah
county: tooele
city: Rush Valley
address: 630 S. West Shambip Rd.
gers_id: dbcd2082-4510-481f-8912-3b8ecc021181
overture_version: 5
status: held
lon: -112.46128619999999
lat: 40.33925895
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012012
anchor:
  lon: -112.46128619999999
  lat: 40.33925895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a340fa81861d5cc09d465a2a6f2b4440a340fa81861d5cc076d954826a2b4440aa4b21eb841d5cc00b992b836a2b4440aa4b21eb841d5cc0098783296f2b4440a340fa81861d5cc09d465a2a6f2b4440
  bbox:
  - -112.4613347
  - 40.3391879
  - -112.4612377
  - 40.33933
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
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 100012012 — Clover Ward LDS Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1907 one-story unreinforced red brick Clover Ward meetinghouse 24x33ft10in + north brick addition 16ft7x12ft5in skewed west, steep front gable south facade, double doors transom segmental arch flanked elongated 2/2 windows, recessed round arch in gable, cornice returns, three 2/2 windows each side, cream brick foundation, chimney north slope; cupola removed 1944-60 NOT modelled. Utah SHPO nomination form Sec.7 viewed (NPS PDF not digitized).

## Match decision

Point-in-footprint score 90, 129.2m2 8x16m = main+addition length; strong match.
Anchor = footprint ring vertex-mean (-112.46128619999999, 40.33925895), never the NRHP point [-112.461278, 40.33923900000008].
Footprint 129.2 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.0 m. Eave 4.8m, ridge 8.0 steep gable from form/photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Red-brick tone + cream foundation band, slim seated north-slope chimney, recessed round-arch gable window, cornice returns, segmental-arch double doors flanked by elongated windows, three 2/2 per side; no cupola.

## Judge reviews

# Independent judge — 100012012 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 4/3/3/2/4 = 3.20
Verdict: HELD
Largest discrepancy: Steep front gable, skewed north addition and elongated arched windows read, but red brick reads beige and chimney is oversized/white; gable round arch weak.
footprintProblem: none

Fix instructions: Red-brick tone with cream foundation, slim north-slope chimney, recessed round arch/cornice returns, segmental-arch double doors and three 2/2 windows per side; no cupola.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Steep gable/skewed addition/elongated arched windows read; sash bowtie and red brick flat
footprintProblem: none
Regression check / justification: Regression: windows regular 3/side but bowtie, chimney slim/seated, no cupola, silhouette strong. Just under mean bar.
