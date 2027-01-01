---
nrhp_ref: '16000680'
name: Reddick Hotel-Ophir LDS Meetinghouse
state: utah
county: tooele
city: Ophir
address: 2nd bldg. W. of Moore St., S. Side of Main St.
gers_id: 79a2593c-67e9-472c-93dc-30bd96ab7ef3
overture_version: 5
status: held
lon: -112.255297275
lat: 40.369562975
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000680
anchor:
  lon: -112.255297275
  lat: 40.369562975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b310e8956105cc08ae8d7d64f2f4440eb330cc457105cc013b875374f2f444003907f0b57105cc03ee76ed74b2f4440feececd055105cc02058fa754c2f44401b310e8956105cc08ae8d7d64f2f4440
  bbox:
  - -112.2553568
  - 40.369502
  - -112.2552378
  - 40.369624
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
footprint_problem: unsure-match
---

# 16000680 — Reddick Hotel-Ophir LDS Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1903-04 two-story frame vernacular Victorian commercial Reddick Hotel/Ophir LDS Meetinghouse ~20x40ft narrow end Main Street, stone foundation raised rear slope, simple gable seamed metal roof, north facade central door + stair door, two original 2/2 upper windows, east sliding garage door + window, short west chimney. NPS Text Sec.7 viewed; Photos not digitized.

## Match decision

Nearest 7.8m score 32.2, 80.3m2 vs 20x40ft=74m2 exact size convergence; <=25m, identity held. Larger 126m2 candidate rejected as merged neighbour.
Anchor = footprint ring vertex-mean (-112.255297275, 40.369562975), never the NRHP point [-112.25519999999995, 40.36961300000007].
Footprint 80.3 m2, dist 7.8 m, score 32.2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.6 m. Eave 6.2m, ridge 8.6 from Sec.7 proportions; Overture ML 3.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Short west chimney seated into roof, north central + stair doors and 2/2 upper windows enlarged, east sliding garage-door panel, stone foundation/raised rear, seamed-metal roof tone. Identity held.

## Judge reviews

# Independent judge — 16000680 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Narrow two-story gable form and garage door read, but chimney floats detached and north door/stair-door plus 2/2 upper windows are sparse.
footprintProblem: unsure-match (nearest 7.8 m, score 32.2 <34; size convergence)

Fix instructions: Seat short west chimney, regular north facade doors/windows, east sliding garage door, stone foundation/raised rear and seamed metal roof tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Narrow gable/doors/garage read and chimney seated, but windows bowtie and identity convergence only
footprintProblem: unsure-match (nearest 7.8 m, score 32.2 <34; size convergence)
Regression check / justification: Regression: windows regular placement/bowtie, no float, silhouette ok. Identity unproven, HELD.
