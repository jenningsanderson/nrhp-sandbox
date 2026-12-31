---
nrhp_ref: '84000420'
name: Tooele Carnegie Library
state: utah
county: tooele
city: Tooele
address: 47 E. Vine St.
gers_id: f8949ba0-d8c9-4206-ba4f-e5a19cd10612
overture_version: 2
status: held
lon: -112.29734685
lat: 40.5308209
eave_height_m: 5.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000420
anchor:
  lon: -112.29734685
  lat: 40.5308209
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008d63247b04135cc0ffc23c75f6434440bf47fdf50a135cc00bcd1a61f6434440bf47fdf50a135cc056c50a6def434440a2aa532f09135cc062cfe858ef434440a2aa532f09135cc0ef213c35f243444044f3a55c06135cc0ef213c35f24344409ef6ef5506135cc0b5577ac8ef434440f2704c6004135cc0c16158b4ef4344408d63247b04135cc0ffc23c75f6434440
  bbox:
  - -112.297544
  - 40.5307418
  - -112.2971421
  - 40.5309588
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

# 84000420 — Tooele Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1911 Classical Revival Carnegie Library long rectangular gable end street temple-form, door centered flanked windows, portico spanning south facade four columns, low-pitch gable fishscale shingles gable, cornice returns wide frieze, painted brick, 1973 west wing joins courthouse not modelled. Photos viewed: south portico pediment, side windows.

## Match decision

Nearest 6.2m score 33.8 named Tooele Pioneer Museum 648.9m2 merged library+courthouse complex; library sculpted in east strip, identity held. Dup-GERS vs courthouse flagged.
Anchor = footprint ring vertex-mean (-112.29734685, 40.5308209), never the NRHP point [-112.29738453899995, 40.53101379900005].
Footprint 648.9 m2, dist 6.2 m, score 33.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Tooele Pioneer Museum'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 5.2 m, total 7.8 m. Eave 5.2m, ridge 7.8 from photos; Overture ML 5.8 approx.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Pediment made solid panel with fishscale/timber strips, wide frieze + cornice returns, four portico columns enlarged, centred door flanked by windows, regular side bays densified. Merged identity held.

## Judge reviews

# Independent judge — 84000420 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Four-column portico reads but pediment is a broken triangle, side window rhythm sparse and temple-form frieze/cornice returns weak.
footprintProblem: merged (648.9 m2 library+courthouse complex; east strip sculpted within)

Fix instructions: Re-root to library strip; solid low-pitch pediment with fishscale gable, wide frieze/cornice returns, centred door flanked by windows and regular side bays.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Four-column portico reads but pediment is broken triangles and side rhythm sparse
footprintProblem: merged (648.9 m2 library+courthouse complex; east strip sculpted within)
Regression check / justification: Regression: bowtie windows, pediment overlap, columns grounded. Merged trace, HELD.
