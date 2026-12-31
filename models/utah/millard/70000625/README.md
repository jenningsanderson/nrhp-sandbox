---
nrhp_ref: '70000625'
name: Utah Territorial Capitol
state: utah
county: millard
city: Fillmore
address: Center St. between Main and 100 West St.
gers_id: e3a94e7b-c9c7-42c1-a7be-0d552d725d60
overture_version: 1
status: held
lon: -112.3250361
lat: 38.9677171
eave_height_m: 9.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000625
anchor:
  lon: -112.3250361
  lat: 38.9677171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b289595cb145cc0aac65c63e17b4340c0b91a34cf145cc08147af61e17b4340609ad832cf145cc0018173ebda7b4340bc085394cb145cc02b0021edda7b43401b289595cb145cc0aac65c63e17b4340
  bbox:
  - -112.3251467
  - 38.9676184
  - -112.3249255
  - 38.9678158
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
footprint_problem: merged
---

# 70000625 — Utah Territorial Capitol

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1852-55 red sandstone Territorial Capitol south wing only built (planned central mass + 4 wings), 60x40ft three stories, eight rooms/floor, legislative chamber top, copper roof renewed 1927, annex 1932. Photo viewed: flat/low roof heavy cornice, quoins, regular sash 3 floors, three chimneys, side entrance porch stairs.

## Match decision

Nearest 8.8m score 31.2, named 'Territorial Statehouse State Park Museum', 416.8m2 includes annex; wing sculpted within trace, identity held for merged annex.
Anchor = footprint ring vertex-mean (-112.3250361, 38.9677171), never the NRHP point [-112.32522611299999, 38.96774057600004].
Footprint 416.8 m2, dist 8.8 m, score 31.2, sources ['OpenStreetMap'], name 'Territorial Statehouse State Park Museum'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 9.6 m, total 11.2 m. Eave 9.6m three stories, roof 11.2, chimneys 12.4 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Annex block removed (60x40ft wing only), third-story regular sash densified, heavy cornice + segmented quoins, three full seated chimneys, red sandstone tone, side porch/stairs.

## Judge reviews

# Independent judge — 70000625 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Only two window rows for a three-story red-sandstone capitol, chimneys sunk/tiny, annex block intrudes and stone reads beige.
footprintProblem: merged-annex (416.8 m2 trace includes 1932 annex; 60x40 ft wing sculpted within)

Fix instructions: Re-root/scale to 60x40 ft wing, add third-story regular sash, heavy cornice/quoins, three full chimneys, red sandstone tone and side porch/stairs; exclude or clearly separate annex.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Three-story sash/quoins/cornice now read but wing sits in merged annex trace; red tone flat
footprintProblem: merged-annex (416.8 m2 trace includes 1932 annex; 60x40 ft wing sculpted within)
Regression check / justification: Regression: bowtie windows regular rows, chimneys seated, low roof ok, porch grounded. Merged trace, HELD.
