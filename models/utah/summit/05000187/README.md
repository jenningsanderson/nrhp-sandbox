---
nrhp_ref: 05000187
name: Maycock, John, Cabin
state: utah
county: summit
city: Kamas
address: Approx. 20 mi. NE of Kamas and 0.5 mi. W of UT 150, Wasatch-Cache National
  Forest
gers_id: a8064edd-dbf1-412e-81f8-7c26acb2a146
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -110.95809002
lat: 40.6809578
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000187
anchor:
  lon: -110.95809002
  lat: 40.6809578
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000306fc44950bd5bc0ae3f2e162b574440a094ff7f52bd5bc0de95b8e92a5744408e40176852bd5bc015b5ea292857444054bb703150bd5bc0e55e605628574440306fc44950bd5bc0ae3f2e162b574440
  bbox:
  - -110.9581604
  - 40.6809132
  - -110.9580196
  - 40.6810024
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Maycock, John, Cabin (05000187)

## Evidence
Square log cabin 29.5x29.5 ft on log piers/boulders, steeply pitched wood-shingle roof, native rock chimney, screened porch the full east side with 6 large screened windows, multi-pane fixed windows (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 explicitly rejected: named 'John Grix Cabin'; the nomination places the Maycock cabin ~50 ft north of the Grix cabin. Candidate 1 (a8064edd, 106.0 m2, centroid north of the point) is the only other cabin footprint and is accepted by position/size convergence; identity held because score is low (8.2) and distance 31.8 m.
Chosen footprint: GERS a8064edd-dbf1-412e-81f8-7c26acb2a146 (Overture 2026-12-16.0, version
1), area 106.0 m2, candidate score 8.2, distance 31.8 m.
Anchor is the footprint ring vertex-mean (-110.95809002, 40.68095780),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
slope windows removed to gable attic windows so steep shingled gable reads; rock chimney enlarged with stone bands; log courses and six screened porch panels added. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Maycock, John, Cabin (05000187). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Identity unresolved (score 8.2, 31.8 m, next to rejected Grix Cabin); roof reads part-hip with dormer-like windows in the slope rather than the steep shingled gable in the photo.
footprintProblem: unsure-match
Regression check: Screened porch open on posts with dark screening; windows regular; rock chimney present but brown/plain.
Justification: Square log cabin, full-side screened porch and chimney are recognisable, but cache does not prove identity and roof/opening detail diverges from photo.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.46, 0.34, 0.23), roof (0.42, 0.32, 0.24), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved next to rejected Grix Cabin; enlarged chimney reads pale-capped rather than native rock.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: slope windows removed so steep shingled gable reads, log courses and six screened porch panels added; screened-panel X marks are painter artifacts, no geometry regression.
Justification: Square log cabin, steep roof, screened east porch and log palette match Section 7/photo, but identity-held stays HELD.
