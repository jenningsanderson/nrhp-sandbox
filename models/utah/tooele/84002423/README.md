---
nrhp_ref: '84002423'
name: Rich, John T., House
state: utah
county: tooele
city: Grantsville
address: 275 W. Clark St.
gers_id: 748b5763-38cd-47af-837a-4f1c7372f7bc
overture_version: 5
status: held
lon: -112.47256716666668
lat: 40.601987650000005
eave_height_m: 6.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002423
anchor:
  lon: -112.47256716666668
  lat: 40.601987650000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000070743a353c1e5cc08736001b104d4440f1b677b2401e5cc08736001b104d4440f1b677b2401e5cc0b82231410d4d4440fe5360b73e1e5cc0b82231410d4d444033f4f4b63e1e5cc0ca4ba36e0c4d44403ad4a5353c1e5cc05f0b7a6f0c4d444070743a353c1e5cc08736001b104d4440
  bbox:
  - -112.4726988
  - 40.6019419
  - -112.4724248
  - 40.602054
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

# 84002423 — Rich, John T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1880 two-story adobe Italianate box stuccoed, long rectangular two rooms wide/deep rear kitchen extension, small rectangular facade bay + large two-story east bay, double doors small porch flat roofs brackets jigsaw trim, low truncated hip overhang eaves, long narrow windows hood headers, east porch turned balustrade. Photos viewed: north facade bay+porch, east bay porch.

## Match decision

Nearest 17.1m score 22.9, 258.5m2; <=25m convergence, identity held. Dup candidate 748b5763 vs Grantsville First Ward list rejected there (east of church = Rich house).
Anchor = footprint ring vertex-mean (-112.47256716666668, 40.601987650000005), never the NRHP point [-112.47237623499996, 40.60179504400003].
Footprint 258.5 m2, dist 17.1 m, score 22.9, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.6 m, total 8.6 m. Eave 6.6m, truncated hip 8.6 from photos; Overture ML 5.2 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Truncated hip rebuilt with overhang/brackets + flat cap (no oversailing slab), projecting facade + two-story east bays with long narrow hood-header windows, porch balustrade. Identity held.

## Judge reviews

# Independent judge — 84002423 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Truncated hip becomes an oversailing flat slab; facade/east bays, double-door porch, hood-header long windows and jigsaw trim under-read.
footprintProblem: unsure-match (nearest 17.1 m, score 22.9 <34)

Fix instructions: Verify identity; proper truncated hip with overhang/brackets, projecting facade and two-story east bays, porch/balustrade and regular long narrow windows.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Truncated hip is overlapping flat slabs; facade/east bays and hood-header windows under-read, beige walls
footprintProblem: unsure-match (nearest 17.1 m, score 22.9 <34)
Regression check / justification: Regression: bowtie windows, roof-slab overlaps, silhouette generic box. Identity unproven, HELD.
