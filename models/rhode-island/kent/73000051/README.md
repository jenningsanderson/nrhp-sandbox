---
nrhp_ref: '73000051'
name: Windmill Cottage
state: rhode-island
county: Kent
city: East Greenwich
address: 144 Division St.
gers_id: ff9481e0-640d-40c9-b955-1992b02b566e
overture_version: 2
status: held
lon: -71.45591243125
lat: 41.6636051375
eave_height_m: 6.3
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000051
sculpt: sculpt.py
anchor:
  lon: -71.45591243125
  lat: 41.6636051375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000001e030d912edd51c025abc722f2d44440d093d7ef2edd51c0c06f8d19f2d444403b472e492fdd51c084fbb781f1d44440414c1d3f2fdd51c04f5ebfbbf0d44440a7fd20dc2edd51c0a3a4d12ef0d4444054d44fee2ddd51c0c119a144f0d44440b9ca6ec12ddd51c0400576ebebd44440b4b4ae2c2cdd51c0d5f25e10ecd44440e98255502cdd51c0387e4d7befd444401994c4ed2bdd51c09db98784efd44440f54718062cdd51c0784dfeddf1d44440efb5566a2cdd51c01312c4d4f1d4444096c915832cdd51c0ade4be30f4d44440d17f6a172edd51c018f7d50bf4d444400004070f2edd51c042621635f3d44440e25d899b2edd51c08a288128f3d444401e030d912edd51c025abc722f2d44440
  bbox:
  - -71.4560111
  - 41.6634497
  - -71.4558062
  - 41.6637021
publishable: false
held_reason: held pending review
review_status: sculptor only, awaiting independent judge; no score claimed
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: 40fd07a2-5597-47f6-ab40-8f8f173d5d28
  judge_agent: 1b6e5026-c6a8-4a8b-86ba-ce75e9c07049
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000051 — Windmill Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1800 house 2.5 storeys gable-roofed, low stone foundation, timber frame clapboarded, five-room centre-chimney plan; early SE kitchen ell, slight gabled western projection, c.1870 rear extension embracing windmill.
- North entrance front: four irregular openings/floor, door between two eastern and one western windows, fluted Ionic pilasters/entablature, untrimmed windows with slim board hoods on first floor, dark shutters in photo.
- Windmill c.1790 moved 1870 to SW corner: four storeys, octagonal tapering, painted shingles, bee-hive/bonnet shingled roof, moulded-pediment windows, frieze board with curved brackets below projecting cornice. Photo from north viewed.

## Match decision

Chosen ff9481e0 score 64.4 dist 0.6m area 282.1m2 name-sim 1.00 'Windmill Cottage' (>=34); outline octagon+house+ell matches composite form. Identity: certain.
Chosen GERS ff9481e0-640d-40c9-b955-1992b02b566e (Overture version 2, score 64.4,
dist 0.6m, area 282.1m2). Anchor = footprint ring vertex-mean
(-71.45591243125, 41.6636051375), never the NRHP point (-71.45585288099994, 41.66370708200003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; House eave 6.3m ridge 9.2m (2.5 storeys); windmill 11.5m to cornice, bonnet total 13.8m (4 storeys, photo); Overture height 5.37m not total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.

## Judge reviews

# Independent judge — 73000051 Windmill Cottage

Final scores: massing 3.5, openings 3.0, features 3.5, materials 4.0, footprint 4.0, mean 3.60
Verdict: PASS (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Windmill bonnet is two stacked octagonal cones (faceted pyramid) rather than a smooth bee-hive/bonnet profile, tower windows are placed on offset floating segments rather than octagon faces, and the house's double gable roofs/large southern ell compete with the north entrance front, which the render viewpoint does not show.
footprintProblem: none

## Justification
Identity certain: named match, outline octagon+house+ell matches composite form. Regression/detail: stage-3 = candidate; north front 4 irregular openings with door placement and first-floor shutters in code; windows regular, no regression beyond bonnet faceting.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Smooth the bonnet profile with more rings; seat tower windows on actual octagon faces with moulded pediments; add frieze/bracket detail readably; verify ell sizes against footprint; add first-floor board hoods and second-floor shutters to match photo.
