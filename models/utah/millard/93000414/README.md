---
nrhp_ref: '93000414'
name: Partridge, Edward and Elizabeth, House
state: utah
county: millard
city: Fillmore
address: 10 S. 200 West
gers_id: 3b128b80-038b-4243-999b-4d1b4a535305
overture_version: 2
status: held
lon: -112.329633625
lat: 38.968394
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000414
anchor:
  lon: -112.329633625
  lat: 38.968394
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006bf0be2a17155cc0a933f790f07b4340b3b6291e17155cc08159a148f77b43404da3c9c518155cc052d50451f77b43403561fbc918155cc0bebf417bf57b4340dbfb54151a155cc08e3ba583f57b4340dbfb54151a155cc04e8061f9f37b4340d658c2da18155cc07d04fef0f37b4340be16f4de18155cc079af5a99f07b43406bf0be2a17155cc0a933f790f07b4340
  bbox:
  - -112.329717
  - 38.968279
  - -112.329536
  - 38.968485
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: too-big
---

# 93000414 — Partridge, Edward and Elizabeth, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1871-72 reddish sandstone house 20x34ft 1.5 stories full basement, central passage, thick stone walls, paired diagonal brick chimney stacks both ridge ends, hip-roofed entry porch, multi-light casement windows 33x69in, Gothic Revival brackets. NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in-footprint score 90, 236.8m2 trace larger than 63m2 house (includes yard/additions); house sculpted within, identity held.
Anchor = footprint ring vertex-mean (-112.329633625, 38.968394), never the NRHP point [-112.32957917999994, 38.96843897800005].
Footprint 236.8 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stone palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.6 m. Eave 5.6m incl basement, ridge 8.6 from photos; Overture ML 3.0 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Hip-roofed entry porch with balcony deck/columns/rail above (replacing wide-awning read), regular 33x69in casements in gaps, Gothic eave brackets, reddish sandstone tone. Too-big trace identity held.

## Judge reviews

# Independent judge — 93000414 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Paired diagonal chimneys read, but hip entry porch/balcony becomes a wide flat awning, multi-light casements sparse and reddish sandstone reads beige.
footprintProblem: too-big (236.8 m2 trace vs c.63 m2 house; house sculpted within)

Fix instructions: Re-root to 20x34 ft house, hip-roofed entry porch with balcony, regular 33x69 in casements, Gothic brackets and reddish stone tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Porch/balcony and paired chimneys read, but casements bowtie and house sits in oversize trace
footprintProblem: too-big (236.8 m2 trace vs c.63 m2 house; house sculpted within)
Regression check / justification: Regression: windows regular placement/bowtie, chimneys seated, porch grounded. Too-big trace, HELD.
