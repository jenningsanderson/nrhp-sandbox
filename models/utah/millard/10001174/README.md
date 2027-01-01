---
nrhp_ref: '10001174'
name: Fillmore American Legion Hall
state: utah
county: millard
city: Fillmore
address: 80 S Main St
gers_id: 06e3551f-2ed8-4b58-8213-c38d582a5559
overture_version: 2
status: held
lon: -112.3248325
lat: 38.96933683333334
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001174
anchor:
  lon: -112.3248325
  lat: 38.96933683333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000537b116dc7145cc0452dcdad107c43406abddf68c7145cc0075f984c157c43407a8cf2cccb145cc0a8565f5d157c4340624a24d1cb145cc055302aa9137c4340693ba6eeca145cc055302aa9137c434051f9d7f2ca145cc015a930b6107c4340537b116dc7145cc0452dcdad107c4340
  bbox:
  - -112.32494
  - 38.969259
  - -112.324671
  - 38.969402
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 10001174 — Fillmore American Legion Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1924-25 one-story Rustic log American Legion Hall, T footprint: large elliptical-octagon meeting hall front (east) segments 21/27ft, smaller rear hall west, full-width wrapping porch round log supports concrete deck, hipped shake roof belcast eaves exposed rafters, pedimented hip entrance, cobblestone chimneys NW/SW. NPS Text Sec.7 viewed; Photos not digitized.

## Match decision

REASSIGNED: top 77e787bb 199.8m2 7x29m strip rejected as porch/edge trace; chosen 06e3551f (18.1m, 316.9m2) east octagon block + west rear wing exactly T-plan of Sec.7. Identity held.
Anchor = footprint ring vertex-mean (-112.3248325, 38.96933683333334), never the NRHP point [-112.32497483899999, 38.969122094000056].
Footprint 316.9 m2, dist 18.1 m, score 21.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.2 m, total 7.0 m. Eave 4.2m, hip ridge 7.0 from Sec.7 proportions; Overture ML 3.7 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Darkened to Rustic log with horizontal log banding, round-log porch supports + deck, exposed-rafter brackets, pedimented hip entry retained, cobblestone chimneys seated/enlarged. Identity held.

## Judge reviews

# Independent judge — 10001174 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/2/3/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Elliptical-octagon hall/porch mass reads, but walls are smooth beige rather than Rustic log and cobblestone chimneys/rafters/belcast eaves are weak.
footprintProblem: unsure-match (reassigned, 18.1 m, score 21.9; T/octagon convergence)

Fix instructions: Verify identity; darken to log walls with horizontal log banding, round-log porch supports, exposed rafters, pedimented hip entry and cobblestone chimneys.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Log banding/porch read but openings sparse and belcast eaves/rafters weak; octagon hall not clear
footprintProblem: unsure-match (reassigned, 18.1 m, score 21.9; T/octagon convergence)
Regression check / justification: Regression: bowtie windows, chimneys seated, porch supports grounded. Identity unproven, HELD.
