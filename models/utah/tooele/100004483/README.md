---
nrhp_ref: '100004483'
name: Clegg, Peter, House
state: utah
county: tooele
city: Tooele
address: 8 South 100 East
gers_id: 9cb97030-e4e7-4a96-a3d5-4a5ee0c43f07
overture_version: 5
status: held
lon: -112.29602146666667
lat: 40.53031181666667
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004483
anchor:
  lon: -112.29602146666667
  lat: 40.53031181666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b4379d09f2125cc04677b581e043444067ce9fdbf0125cc0db368c82e04344407f106ed7f0125cc0672783a3e443444078eba122f3125cc038a3e6abe44344404867052bf3125cc0a629029cde4344409cf5ce0df2125cc0a629029cde434440b4379d09f2125cc04677b581e0434440
  bbox:
  - -112.2960918
  - 40.530231
  - -112.2959498
  - 40.530416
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

# 100004483 — Clegg, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1903 two-story brick Victorian Eclectic/Queen Anne central-block-with-projecting-bays, two projecting bays incl octagonal bellcast roof, formal porches east (100 East) + north (Vine), two-story frame ell SW vinyl siding, belt course water table, original wood windows. NPS Text Sec.7 + embedded photos viewed.

## Match decision

Point-in-footprint score 90, 202.9m2; strong match. Carnegie candidate f8949ba0 in list rejected (separate record).
Anchor = footprint ring vertex-mean (-112.29602146666667, 40.53031181666667), never the NRHP point [-112.29604199999994, 40.53033800000003].
Footprint 202.9 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.4 m. Eave 6.6m, ridge 9.4 from photos; Overture height 6.3 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Bellcast octagonal bay enlarged, east/north formal porches with rails, regular two-story wood-window rhythm, belt course + water table, vinyl-sided SW ell contrasted in trim tone, chimney seated.

## Judge reviews

# Independent judge — 100004483 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Projecting/octagonal bays and porches read, but two-story Queen Anne window rhythm, belt course/water table and frame ell distinction are muted.
footprintProblem: none

Fix instructions: Enlarge bellcast octagonal bay, formal east/north porches, regular original wood windows, belt course and vinyl-sided SW ell contrast.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Bellcast bay/porches read but two-story window rhythm sparse and frame ell contrast muted
footprintProblem: none
Regression check / justification: Regression: bowtie windows, porch posts grounded, roof overlaps minor. Openings below bar.
