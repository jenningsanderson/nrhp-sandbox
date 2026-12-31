---
nrhp_ref: '84002426'
name: Tooele Valley Railroad Complex
state: utah
county: tooele
city: Tooele
address: 35 N. Broadway
gers_id: 4a602a74-89cc-4e24-b030-b5d4fffa851d
overture_version: 3
status: held
lon: -112.28870216
lat: 40.5310755
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002426
anchor:
  lon: -112.28870216
  lat: 40.5310755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000099501c9b78125cc0d2cf8a5efc4344407f445db57c125cc038f7578ffb434440a34bee667c125cc0813ffcfcf743444087b7184d78125cc01b182fccf8434440cec29e7678125cc0bb65e2b1fa43444099501c9b78125cc0d2cf8a5efc434440
  bbox:
  - -112.2888616
  - 40.5310055
  - -112.2885926
  - 40.5311392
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
    iteration continues
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
---

# 84002426 — Tooele Valley Railroad Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1909 one-story brick Tooele Valley Railroad depot 61ft4x31ft3 raised concrete foundation, wood dock east/north/south 4ft high 8ft wide, three-part bay window south telegrapher, arched brick window rows, doorways square transoms, hip roof. Section house/shed/cars in complex NOT modelled. Photos viewed: hip depot bay, dock.

## Match decision

Score 106.7 point-in named 'Tooele Valley Railway Depot', 259.5m2 vs 61x31ft=177m2 trace includes dock; strong match.
Anchor = footprint ring vertex-mean (-112.28870216, 40.5310755), never the NRHP point [-112.28876742199998, 40.531110255000044].
Footprint 259.5 m2, dist 0.0 m, score 106.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Tooele Valley Railway Depot'.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.2 m. Eave 4.6m, hip ridge 7.2 from photos; Overture ML 4.8 approx eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Dock kept as raised platform (not building mass), south three-part telegrapher bay enlarged with arched glazing, arched brick window rows densified, square-transom doors retained, brick tone.

## Judge reviews

# Independent judge — 84002426 (tooele)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Hip depot and dock platform read, but three-part telegrapher bay, arched brick window rows and raised dock hierarchy are small/sparse; brick beige.
footprintProblem: too-big (259.5 m2 trace includes dock vs 177 m2 depot; named match)

Fix instructions: Keep dock as platform not building mass; enlarge south three-part bay, arched window rows, square-transom doors and brick tone.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Hip depot/dock/bay read but arched window rows sparse and trace includes dock beyond depot
footprintProblem: too-big (259.5 m2 trace includes dock vs 177 m2 depot; named match)
Regression check / justification: Regression: bowtie windows, dock platform grounded, silhouette ok. Too-big trace, HELD.
