---
nrhp_ref: 84002244
name: Carling, Benedictus, House
state: utah
county: summit
city: Park City
address: 660 Rossie Hill Dr.
gers_id: 1ba1d115-02b7-4e3e-bdb3-fc24ffeee810
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.48842905
lat: 40.64445854
eave_height_m: 3.9
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002244
anchor:
  lon: -111.48842905
  lat: 40.64445854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000a846f99342df5bc02d0abb287a5244403f15dcb43edf5bc073caeda87b524440928664123fdf5bc07eb4eed57d524440c73a66ea3fdf5bc05bde0b827d524440aa0ab20a40df5bc07e3e25427e524440fd92437a40df5bc0d7135d177e524440387de2a540df5bc0a7d13f1c7f52444050ea268c41df5bc0077e54c37e524440cd7e38a341df5bc06039e74c7f524440a389c10d42df5bc0e38dcc237f5244401a19e42e42df5bc0182bc5e97f524440730289dc42df5bc0954ca9a67f5244402b5327fb42df5bc09532045b8052444054faaead44df5bc0b9c667b27f524440549e8a6544df5bc078dd11047e524440a76b370b45df5bc049fd50c47d524440a7261cd544df5bc09d5d08837c5244403685df9744df5bc079115c9b7c5244400dd81f7244df5bc03e4162bb7b5244402bacaf0944df5bc0262da6e37b52444001e8e6d143df5bc080924c987a52444008944db942df5bc014dc59057b524440a846f99342df5bc02d0abb287a524440
  bbox:
  - -111.4885891
  - 40.644353
  - -111.4882023
  - 40.6445421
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Carling, Benedictus, House (84002244)

## Evidence
1-story hall-and-parlor c.1890, gable roof, original rear shed extension, drop siding facade / board-and-batten gable ends, door slightly off-center between two 2-over-2 windows, second east door into rear shed, small stairs/platform (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted (1ba1d115, score 90.0, point-in-footprint) but identity held: 415.6 m2 / 23-point trace is merged/oversize for the documented hall-and-parlor; the house is modelled at documented scale within the trace near the NRHP point.
Chosen footprint: GERS 1ba1d115-02b7-4e3e-bdb3-fc24ffeee810 (Overture 2026-12-16.0, version
2), area 415.6 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.48842905, 40.64445854),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
6.8 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
documented house kept at scale within merged trace (duplicate overlay roof removed in regression pass), door-between-windows enlarged, east shed door, platform and board-and-batten gable strips added. Identity/merged trace remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Carling, Benedictus, House (84002244). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 415.6 m2/23-point trace is merged/oversize and identity held; grey roof is fragmented overlapping planes with floating brown wall sheets behind the house.
footprintProblem: merged
Regression check: Gable hall-and-parlor and rear shed present; door-between-windows weak; floating planes are real geometry.
Justification: Dark siding/gable outline match photo at documented scale within trace, but merged footprint and roof geometry hold it.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.36, 0.26, 0.19), roof (0.55, 0.57, 0.58), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity held on merged/oversize trace; board-and-batten gable ends are only vertical strips.
footprintProblem: merged
Regression check: Stage 5 vs 3: duplicate overlay roof removed, door-between-windows enlarged, east shed door/platform added; roof cleaner, rhythm regular, no regression.
Justification: Hall-and-parlor at documented scale within merged trace, rear shed and dark siding match photo/Section 7, but merged/identity-held stays HELD.
