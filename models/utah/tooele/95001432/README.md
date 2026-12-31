---
nrhp_ref: '95001432'
name: Grantsville School and Meetinghouse
state: utah
county: tooele
city: Grantsville
address: 90 N. Cooley Ln.
gers_id: 1e808dd4-d8ae-4b2d-b8fe-78bb23e3b114
overture_version: 2
status: held
lon: -112.4739064
lat: 40.601968875
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001432.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001432.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001432
anchor:
  lon: -112.4739064
  lat: 40.601968875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cae2fe23531e5cc0e16d94ab0e4d4440f2cb05d3551e5cc0162532bd0e4d4440f2cb05d3551e5cc0410c74ed0b4d4440cae2fe23531e5cc0410c74ed0b4d4440cae2fe23531e5cc0e16d94ab0e4d4440
  bbox:
  - -112.4739883
  - 40.6019265
  - -112.4738245
  - 40.6020123
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 95001432 — Grantsville School and Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1867 one-story adobe brick Greek Revival temple-form school/meetinghouse, stone foundation stucco, facade double doors flanked pair windows, three windows each side, rear no openings, 6/6 sash shutters originally, cornice returns pedimented doorway, wood shingle roof, concrete porch/ramp. Photos viewed: white temple form, side windows.

## Match decision

Nearest 18.2m score 21.8 named 'Donner-Reed Museum' 129.7m2; <=25m name/size convergence, identity held. Old Grantsville Church candidate rejected (separate record).
Anchor = footprint ring vertex-mean (-112.4739064, 40.601968875), never the NRHP point [-112.47368289899998, 40.602093671000034].
Footprint 129.7 m2, dist 18.2 m, score 21.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Donner-Reed Museum'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6m, ridge 7.4 from photos; Overture ML 4.1 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

White stucco brightened, three 6/6 windows per side, double doors flanked by pair windows, pedimented doorway porch, cornice returns, concrete porch/ramp. Identity held.

## Judge reviews

# Independent judge — 95001432 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Temple-form school/meetinghouse reads, but side rhythm is two windows versus three, pedimented doorway/cornice returns weak and white stucco reads beige.
footprintProblem: unsure-match (nearest 18.2 m, score 21.8 <34; named convergence)

Fix instructions: Verify identity; three 6/6 windows per side, double doors flanked by pair windows, pedimented doorway, cornice returns, white stucco and concrete porch/ramp.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Temple form, three windows/side and pedimented porch read; sash bowtie and identity convergence only
footprintProblem: unsure-match (nearest 18.2 m, score 21.8 <34; named convergence)
Regression check / justification: Regression: windows regular placement/bowtie, porch grounded, silhouette strong. Identity unproven, HELD.
