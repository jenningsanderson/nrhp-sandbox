---
nrhp_ref: 01000962
name: Robins, Merien, and Rosabelle, House
state: utah
county: millard
city: Scipio
address: 110 West 200 North
gers_id: dc2320aa-da60-4151-8db0-99ed90036141
overture_version: 2
status: held
lon: -112.1064193
lat: 39.248618525
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000962.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000962.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000962
anchor:
  lon: -112.1064193
  lat: 39.248618525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae23b31fce065cc0ab39e576d49f434089867b1bd1065cc046d09849d49f434036711706d1065cc08f7461ffd09f43405b0e4f0ace065cc0899d842dd19f4340ae23b31fce065cc0ab39e576d49f4340
  bbox:
  - -112.1065129
  - 39.2485656
  - -112.1063257
  - 39.2486714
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

# 01000962 — Robins, Merien, and Rosabelle, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1900 1.5-story beige brick central-block-with-projecting-bays, stone foundation, multiple gables, cross gable N-S, square SE bay with tall pointed hip 'witches hat', red rock-faced brick water table/stringcourse/hoods, NE porch (Tuscan columns) + SW porch, diamond/keyhole stained glass, two chimneys. NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in-footprint score 90, 174.4m2; strong match, margin over 17.8.
Anchor = footprint ring vertex-mean (-112.1064193, 39.248618525), never the NRHP point [-112.10632692899998, 39.24857393000008].
Footprint 174.4 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.6 m. Eave 5.2m 1.5 stories, ridge 7.8, bay spire 8.6 from photos; Overture ML 3.9 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Densified regular tall sash between existing bays, enlarged SE bay glazing + taller pointed hip, red rock-faced water-table/hood bands, diamond/keyhole discs, porch rails.

## Judge reviews

# Independent judge — 01000962 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: SE square bay/witches-hat and porches read, but openings are sparse/bowtied and red-brick water-table/stringcourse/hoods and stained glass barely register against the photo.
footprintProblem: none

Fix instructions: Densify regular tall sash on all elevations, enlarge bay glazing and pointed hip, add red rock-faced bands/hoods, diamond/keyhole glass and porch columns/rail.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Witches-hat bay is undersized vs photo and tall sash render as large red bowties; opposite elevation largely blank
footprintProblem: none
Regression check / justification: Regression: bowtie windows, no floating features, silhouette/porches read, no overlaps. Fix added bands/porch rails but openings still fail regularity.
