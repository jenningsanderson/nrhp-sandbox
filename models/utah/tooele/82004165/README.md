---
nrhp_ref: '82004165'
name: Grantsville First Ward Meetinghouse
state: utah
county: tooele
city: Grantsville
address: 297 Clark St.
gers_id: 0fecf31f-2d43-4a0c-ba24-6b2abae327b3
overture_version: 2
status: held
lon: -112.473243325
lat: 40.6019332375
eave_height_m: 5.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004165
anchor:
  lon: -112.473243325
  lat: 40.6019332375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004b9b60ee491e5cc04b7a7313104d444097fe25a94c1e5cc04b7a7313104d4440cdcccccc4c1e5cc0a17609980a4d444068ab370f4c1e5cc06c9159620a4d44400f63d2df4b1e5cc037e0f3c3084d4440ba217cde431e5cc0373c180c094d4440136ae10d441e5cc0acbc2e0d0d4d4440ced83cb3491e5cc0acea40310d4d44404b9b60ee491e5cc04b7a7313104d4440
  bbox:
  - -112.4734375
  - 40.60183
  - -112.4728924
  - 40.6020531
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
footprint_problem: merged
---

# 82004165 — Grantsville First Ward Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1866 Grantsville First Ward Meetinghouse: one-story gable rectangular Greek Revival temple form 60x38ft, adobe stuccoed, boxed cornice returns, quoins repeated around centered facade door, medallion 'LDS Chapel First Ward 1866' above door, double-hung sash transoms, vestry rear 22x18ft similar gable/cornice symmetrical. Photos viewed: white stucco long hall + vestry.

## Match decision

Point-in named 'The Old Grantsville Church' score 90 but 772.9m2 merged later church complex east; original meetinghouse sculpted in west block, identity held. Dup-GERS vs Grantsville School candidate rejected there.
Anchor = footprint ring vertex-mean (-112.473243325, 40.6019332375), never the NRHP point [-112.47320531999998, 40.60187455300007].
Footprint 772.9 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'The Old Grantsville Church'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.0 m, total 8.4 m. Eave 5.0m, ridge 8.4 from photos; Overture ML 6.4 approx total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

White stucco brightened, quoin blocks around facade/centred door, medallion disc enlarged, boxed cornice returns, regular sash with transom strips; vestry retained. Merged-complex identity held.

## Judge reviews

# Independent judge — 82004165 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Long temple-form hall/vestry read, but facade quoins/medallion, boxed cornice returns and sash/transom rhythm are weak within merged church complex.
footprintProblem: merged (772.9 m2 later church complex; original west block sculpted within)

Fix instructions: Re-root to 60x38 ft hall + 22x18 ft vestry, white stucco, quoins around centred door, medallion, cornice returns and regular sash with transoms.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: White temple hall/vestry read but quoins/medallion/cornice returns weak within merged complex
footprintProblem: merged (772.9 m2 later church complex; original west block sculpted within)
Regression check / justification: Regression: bowtie windows, no float, silhouette ok. Merged trace, HELD.
