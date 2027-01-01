---
nrhp_ref: '100005544'
name: Scipio Cooperative Mercantile Institution Building
state: utah
county: millard
city: Scipio
address: 130 North State St.
gers_id: e8459c1b-7962-4162-9db1-93d470d72457
overture_version: 1
status: held
lon: -112.103626625
lat: 39.2468639
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005544
anchor:
  lon: -112.103626625
  lat: 39.2468639
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4b16dac9f065cc03aa5cd829a9f43406b4f24f3a3065cc01c5e10919a9f4340be4d7ff6a3065cc0e86a2bf6979f4340d20f34b09f065cc006b2e8e7979f4340b4b16dac9f065cc03aa5cd829a9f4340
  bbox:
  - -112.1037575
  - 39.2468233
  - -112.1034957
  - 39.2469045
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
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
footprint_problem: none
---

# 100005544 — Scipio Cooperative Mercantile Institution Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1883 1.5-story vernacular Victorian cooperative mercantile store, recently retail/museum. NPS Text/Photos NOT digitized (placeholder PNG returned); evidence from secondary summary + footprint only: material/openings inferred, labelled. Storefront west to State St inferred from address/footprint axis.

## Match decision

Point-in-footprint score 90, 197.7m2 23x9m E-W; strong footprint match, identity of form held for lack of digitized nomination.
Anchor = footprint ring vertex-mean (-112.103626625, 39.2468639), never the NRHP point [-112.10363099999995, 39.24688800000007].
Footprint 197.7 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.6 m. Eave 4.8m 1.5 stories, ridge 7.6 inferred; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Storefront glazing/porch hierarchy and regular side rhythm strengthened, but documented form still cannot be verified: nomination/photos not digitized in cache (judge fix requires that evidence first).

## Judge reviews

# Independent judge — 100005544 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Nomination not digitized: long gabled store is inferred, storefront/openings/material are conjectural and sparse.
footprintProblem: none (point-in-footprint; form identity held for lack of digitized nomination)

Fix instructions: Obtain nomination/photo evidence before refining; then model documented storefront, openings and material instead of inferred rhythm.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: Nomination/photos not digitized in cache (placeholder PDFs); storefront/openings/material remain inferred
footprintProblem: none
Regression check / justification: Regression: bowtie windows, no float, long gable silhouette plausible only. Undigitized, stays HELD.
