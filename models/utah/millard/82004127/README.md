---
nrhp_ref: '82004127'
name: Millard Academy
state: utah
county: millard
city: Hinckley
address: Off US 6 50
gers_id: 5e743fec-0d85-4499-90f2-abb37929c9c6
overture_version: 5
status: held
lon: -112.66931453333332
lat: 39.326489466666665
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004127
anchor:
  lon: -112.66931453333332
  lat: 39.326489466666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d4111b87d52a5cc0eadf3f27cea94340556efd4fd92a5cc05b536a40cea94340af9f596dd92a5cc0b319f1aec4a9434094707c48d32a5cc0a1aeff84c4a9434023fd512fd32a5cc0f7c14362cca94340a58d7e8fd52a5cc097b90a73cca94340d4111b87d52a5cc0eadf3f27cea94340
  bbox:
  - -112.6695207
  - 39.3263098
  - -112.6691397
  - 39.3266068
publishable: false
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
---

# 82004127 — Millard Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

2.5-story brick Millard Academy, Craftsman/Romanesque: wide overhang bellcast gable main N-S rectangle, half-timbered gable sections N/S, brackets, rusticated stone basement, raised rough-brick bands/corbelling, round-arch entrance, symmetrical facade, rear 2.5-story hip extension + one-story side wings, multi-pane windows regular. NPS Text Sec.7 + Photos viewed.

## Match decision

Score 35.0 margin over 21.7, 5.0m, 971.6m2 trace includes wings/rear; strong match. Gymnasium candidate 54611610 is separate record south, not used here (dup-GERS check).
Anchor = footprint ring vertex-mean (-112.66931453333332, 39.326489466666665), never the NRHP point [-112.66934895799994, 39.32664998100006].
Footprint 971.6 m2, dist 5.0 m, score 35.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 8.6 m, total 11.4 m. Eave 8.6m, ridge 11.4 from photos; Overture height 7.5 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

North facade rebuilt as identity: half-timbered gable panel + timbers, bellcast eave/brackets, round-arch entry + gable window, rusticated basement band, dense regular multi-pane windows both floors; side wings subordinated (unchanged mass).

## Judge reviews

# Independent judge — 82004127 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: North facade identity is lost: central half-timbered gable, round-arch entrance and symmetrical multi-pane bays do not read; side wing dominates renders.
footprintProblem: merged (971.6 m2 trace includes rear/side wings)

Fix instructions: Rebuild north facade with bellcast gable, half-timbered gable, brackets, round-arch entry, rusticated basement and dense regular multi-pane windows; subordinate side/rear wings.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: North facade identity still lost: half-timbered gable is beige triangles, round-arch entry/symmetrical bays absent, red vs light photo walls
footprintProblem: merged (971.6 m2 trace includes rear/side wings)
Regression check / justification: Regression: bowtie windows, gable-triangle overlaps, side wing dominates silhouette. Merged trace, HELD.
