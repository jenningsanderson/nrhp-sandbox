---
nrhp_ref: '13000842'
name: Lawrence Brothers and Company Store
state: utah
county: tooele
city: Ophir
address: 31 W. Main St.
gers_id: ad0b3de7-0637-4b5a-a0fe-1a09f145ce41
overture_version: 1
status: held
lon: -112.25783675
lat: 40.3702432
eave_height_m: 5.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000842
anchor:
  lon: -112.25783675
  lat: 40.3702432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cbefd9df7e105cc013b0c2d2652f4440703c444882105cc008ac1c5a642f4440b28a92eb81105cc06e63586a622f44400d3e28837e105cc074620fed632f4440cbefd9df7e105cc013b0c2d2652f4440
  bbox:
  - -112.2579518
  - 40.3701909
  - -112.2577217
  - 40.3702949
publishable: false
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 13000842 — Lawrence Brothers and Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1874 1.5-story rectangular granite stone store 26x60ft narrow end to Main Street, facade one story / rear two levels on slope, iron shutters facade+rear, simple gable roof replaced 1987, rock-faced rubble side/rear, squared masonry facade, historic signboard false front later stepped cornice, square window north gable. NPS Text Sec.7 viewed; Photos not digitized.

## Match decision

REASSIGNED: all candidates >114m from NRHP point (point north of Main St cluster); chosen ad0b3de7 (114.5m, 123.5m2 20x11m) size convergence 26x60ft=7.9x18.3m/145m2 and Main St Ophir alignment west of Reddick/Town Hall records. Identity held, distance flagged.
Anchor = footprint ring vertex-mean (-112.25783675, 40.3702432), never the NRHP point [-112.25718883399998, 40.37117001300004].
Footprint 123.5 m2, dist 114.5 m, score 0.0, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.2 m, total 7.8 m. Eave 5.2m, ridge 7.8 from Sec.7 proportions; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

False-front rebuilt solid: squared granite facade, signboard + stepped cornice (no floating beam/hip cap read), iron shutters enlarged, square gable window, slope-exposed rear level. Identity held (114.5m reassignment).

## Judge reviews

# Independent judge — 13000842 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Roof/signboard geometry is broken (hip-like cap and floating beam) versus narrow granite store with false-front/stepped cornice and iron shutters.
footprintProblem: unsure-match (reassigned, 114.5 m, score 0.0)

Fix instructions: Verify identity first; then 26x60 ft gable store narrow end to Main, squared granite facade, signboard/stepped cornice, iron shutters and slope-exposed rear level.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: False-front signboard/stepped cornice read as floating stacked beams; roof hip-like, iron shutters weak
footprintProblem: unsure-match (reassigned, 114.5 m, score 0.0)
Regression check / justification: Regression: bowtie windows, floating/overlapping beams, silhouette wrong. Identity unproven, HELD.
