---
nrhp_ref: '100003269'
name: Stockton School
state: utah
county: tooele
city: Stockton
address: 18 N Johnson St.
gers_id: 3df5b9ad-041b-4654-aaaf-f18f5b9461e9
overture_version: 5
status: held
lon: -112.35993926666667
lat: 40.45152365
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003269
anchor:
  lon: -112.35993926666667
  lat: 40.45152365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000042435abe09175cc04417d4b7cc39444084d3275e0a175cc008e57d1ccd39444048872c770b175cc0f89fa124c939444073b6251708175cc0a6ef3504c739444080dd448806175cc04417d4b7cc394440c01f234509175cc067b96c74ce39444042435abe09175cc04417d4b7cc394440
  bbox:
  - -112.3600748
  - 40.451386
  - -112.3597737
  - 40.451613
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

# 100003269 — Stockton School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Colonial Revival 1.5-story brick school, raised concrete basement, hipped roof N-S ridge + hipped central projecting bays west/east, overhang exposed rafters, rusticated brick quoins, symmetrical west facade window bands multi-pane steel sash continuous sills, Roman-arched entrance inscribed block, smaller basement windows. NPS Text Sec.7 + embedded photos viewed.

## Match decision

Point-in-footprint score 90, 370.8m2; strong match.
Anchor = footprint ring vertex-mean (-112.35993926666667, 40.45152365), never the NRHP point [-112.35989999999998, 40.451490000000035].
Footprint 370.8 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.8 m, total 8.8 m. Eave 5.8m incl raised basement, ridge 8.8 from photos; Overture ML 5.1 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Symmetrical multi-pane window bands densified with continuous sills both elevations, Roman-arched entrance + inscribed block, rusticated quoin blocks, exposed rafters, smaller basement windows.

## Judge reviews

# Independent judge — 100003269 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Hipped school/bays read, but symmetrical multi-pane steel-sash window bands, Roman-arched entrance, quoins and raised basement are sparse/weak.
footprintProblem: none

Fix instructions: Densify continuous-sill window bands both floors, arched inscribed entrance, rusticated quoins, exposed rafters and smaller basement windows.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Hipped bays/basement read but multi-pane window bands sparse bowties, Roman arch weak
footprintProblem: none
Regression check / justification: Regression: bowtie windows, quoins grounded, silhouette ok. Openings below bar.
