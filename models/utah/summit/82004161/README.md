---
nrhp_ref: 82004161
name: Allen, Thomas L., House
state: utah
county: summit
city: Coalville
address: 98 N. Main St.
gers_id: fb5b6bc9-a123-420b-8e96-9b673a9c4d84
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.39936812
lat: 40.91882835
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004161
anchor:
  lon: -111.39936812
  lat: 40.91882835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003a2927358fd95bc0ea99b91b9f75444086d73f9990d95bc0c1069f419e754440f87eb4498fd95bc03b072a3e99754440e17030e58dd95bc0931ee10f9a7544403a2927358fd95bc0ea99b91b9f754440
  bbox:
  - -111.3994506
  - 40.9187391
  - -111.3992856
  - 40.9189181
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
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
# Allen, Thomas L., House (82004161)

## Evidence
1880s 2-story modified-T, stuccoed brick, sandstone foundation, hipped roof with bell flare and rounded dormers, bracketed cornice, all-wood front bay with stained-glass window above, 1.5-story rear addition, front porch on square columns (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 1 (fb5b6bc9, score 37.3, 2.7 m, 140.2 m2) accepted over candidate 0 (7010d105, 37.6, 2.4 m): photo captions place the porch/bay front on the west facade, i.e. the house stands east of Main St, matching candidate 1 NE of the point; candidate 0 west of the point is rejected on street side. Margin is 0.3, so identity held. Candidate 2 is the Boyden Block trace, not this house.
Chosen footprint: GERS fb5b6bc9-a123-420b-8e96-9b673a9c4d84 (Overture 2026-12-16.0, version
1), area 140.2 m2, candidate score 37.3, distance 2.7 m.
Anchor is the footprint ring vertex-mean (-111.39936812, 40.91882835),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.4 m, total
9.8 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stucco texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
front porch on square columns enlarged; all-wood bay rebuilt 2-story with stained-glass arch window; rounded dormers enlarged/seated; bell-flare eave band and brackets. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Allen, Thomas L., House (82004161). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Identity unresolved (0.3 margin, street-side argument); front porch on square columns and all-wood bay with stained glass barely read, dormers are tiny dark triangles.
footprintProblem: unsure-match
Regression check: Window grid regular but too uniform/awning-like; hipped roof with bell flare weak; no floating geometry.
Justification: Stuccoed-brick 2-story massing is plausible, but signature porch/bay/dormers are under-modelled and identity is unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.88, 0.82, 0.7), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved (0.3 margin); front porch, all-wood bay/stained glass and rounded dormers still barely read under a chaotic roof.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: porch/bay/dormers enlarged and bell-flare band added, facade windows regular; roof-plane overlap persists but is not new regression.
Justification: Stucco palette and modified-T massing are plausible, but identity-held stays HELD.
