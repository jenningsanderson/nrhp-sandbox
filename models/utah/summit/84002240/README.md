---
nrhp_ref: 84002240
name: Beggs, Ellsworth J., House
state: utah
county: summit
city: Park City
address: 703 Park Ave.
gers_id: 442fca93-be22-475d-9242-5b16972d12fd
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.49955445
lat: 40.64874338
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002240
anchor:
  lon: -111.49955445
  lat: 40.64874338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002ee57cb1f7df5bc07c49be6d01534440f44e05dcf3df5bc045f64196055344404bde4ac0f9df5bc0b5c8d17712534440d23f1c7ffddf5bc0d535a49b0e5344402ee57cb1f7df5bc07c49be6d01534440
  bbox:
  - -111.4998472
  - 40.6484811
  - -111.499259
  - 40.6490011
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Beggs, Ellsworth J., House (84002240)

## Evidence
2-story frame box/pyramid variant, projecting cross-wing on facade, pyramid roof over box + gable over cross-wing, small porch with lathe-turned piers and pediment, diamond shingles, broad 1st-floor windows with leaded transoms; adjacent 1-story garage with false front and paired doors (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Park Station, score 90.0, point-in-footprint, but the 1266.4 m2 trace merges house + garage/livery + later High West additions. Documented house (south, at Park Ave/7th) and garage (north) modelled within the trace; trace not filled.
Chosen footprint: GERS 442fca93-be22-475d-9242-5b16972d12fd (Overture 2026-12-16.0, version
3), area 1266.4 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49955445, 40.64874338),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.6 m, total
10.2 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
cross-wing moved to abut the box (no detached tower) within merged trace; diamond-shingle band/disc, leaded transom bands and porch pediment added.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Beggs, Ellsworth J., House (84002240). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 1266.4 m2 trace merges house + garage/livery + later additions; cross-wing reads as a tall narrow tower and diamond shingles/leaded transoms are absent.
footprintProblem: merged
Regression check: Pyramid + cross-wing gable present; small porch open; windows regular; garage modelled separately within trace; no floating parts.
Justification: House+garage composition and grey siding match photo, but merged footprint fit is below 3, so held despite named match.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.62, 0.6, 0.55), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged trace merges house + garage/livery + additions; diamond shingles/leaded transoms are only bands/disc.
footprintProblem: merged
Regression check: Stage 5 vs 3: cross-wing abuts box instead of detached tower, diamond band/disc, transom bands and porch pediment added; windows regular, no regression.
Justification: Pyramid-roof box, projecting cross-wing, small porch and garage wing read within merged trace, footprint keeps it HELD.
