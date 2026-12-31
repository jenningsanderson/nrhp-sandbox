---
nrhp_ref: '85002006'
name: Peter S. Faucett House
state: delaware
county: sussex
city: Georgetown
address: W. Laurel St.
gers_id: 2b0a4ddc-40a2-4baa-8a6c-15dcfa808663
overture_version: 4
status: held
lon: -75.3879967
lat: 38.690216725
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002006
anchor:
  lon: -75.3879967
  lat: 38.690216725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001660692ad5d852c0841a74f85a5843405d7f5c2cd6d852c091589c7b59584340465acfb5d4d852c0aa8c351257584340ff3adcb3d3d852c0320ee48f585843401660692ad5d852c0841a74f85a584340
  bbox:
  - -75.3880721
  - 38.6901572
  - -75.3879213
  - 38.6902762
publishable: false
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c8933a37-5816-42f2-8fb5-244dc90ef888
  judge_agent: 645464d1-6c04-4f44-99cc-0a3729d12ab8
  fix_agent: a3bd578e-5ca8-4a74-a840-bcc83e9672d1
  rejudge_agent: 093491e1-f3a8-45a5-bf1b-c55741fe532b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002006 — Peter S. Faucett House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos 1-3 viewed (facade/west end, west end/rear, rear). Two-story single-pile wood frame, six bays, dark-gray sawn shingles, white trim/shutters, heavy corner pilasters, moulded box cornice with frieze + sawn brackets, Victorian Gothic cross gable with four-light lancet at center of front roof plane, uneven front openings (5 first floor incl. central-ish door with transom/sidelights, 6 second), six-over-six sash, panelled shutters first floor/louvered second; two joined three-bay houses; two-story rear wing one room deep from southwest portion with one-story lean-tos each side.

## Match decision

Top candidate chosen (score 37.7, dist 2.3 m, 82.2 m2): clean 11.2x7.2 m rectangle = six-bay single-pile front core, facade SW. Candidate 1360559b (99.7 m2, 11.4 m NE) rejected as neighbouring house along Laurel St. Footprint covers front core only; rear wing/lean-tos are absent from Overture and are modelled inferred behind the west portion, flagged. Identity probable-confident.
Chosen GERS 2b0a4ddc-40a2-4baa-8a6c-15dcfa808663 v4, score 37.7, dist 2.3 m, area 82.2 m2,
Overture height 5.1523871421813965, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 2.3m']. NRHP point [-75.38793209199997, 38.69024209600008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.3879967, 38.690216725), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Front core u-5.6..5.6 v-3.6..3.6 gable axis u, cross-gable dormer front, uneven six-bay openings, pilasters/cornice/brackets, end chimneys; inferred rear wing + lean-tos NE of west portion.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/brackets/chimneys/dormers as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.4 m. Eave 5.6/ridge 8.2 m, cross-gable 8.4 m from Photos 1-3 proportions (two-story single-pile, steep roof); Overture height 5.15 m is below ridge, not used as total.
Uncertainties: Rear wing extends beyond the Overture footprint (not in ML outline); its size/lean-tos inferred from Sec.7 + rear photo. Bay spacing compressed by 11.2 m footprint width. Anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix, 2026-12-30)
Judge largest discrepancy addressed as far as evidence allows: the documented two-story rear wing (Sec.7, Photos 2-3) is retained but shrunk to its stated one-room depth — projection 4.8→3.4 m beyond the front core, lean-tos shortened/narrowed to match — reducing the inferred mass beyond the Overture footprint, which covers only the front core (still flagged inferred). Related: unevidenced NE chimney removed, remaining SW chimney (Photos 1-2) lowered 9.0→8.4 m = stated total; texture corrected clapboard→shingle-wall (dark sawn shingles). Regression: front uneven six-bay rhythm and cross-gable silhouette unchanged. Render viewed. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 85002006 Peter S. Faucett House (independent, did not sculpt)

Final scores: 3.5/4.0/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Two-story rear wing and both lean-tos are modelled well beyond the Overture footprint, which covers only the front core, so their size/placement is inferred.
footprintProblem: too-small

Justification: Massing/roof 3.5 — two-story single-pile six-bay front core with steep gable matches Photo 1; rear wing/lean-to massing follows Sec.7 and rear photos but is approximate. Openings/bays 4.0 — uneven front rhythm (five first-floor incl. central-ish door, six second), six-over-six sash and white shutters match photos; end/attic lights plausible. Features 3.5 — Victorian Gothic cross gable with lancet, corner pilasters, box cornice/frieze and brackets present; two end chimneys to 9.0 m exceed the stated 8.4 m total and photo evidence is thinner for the second. Materials/color 3.5 — dark-gray walls with white trim/shutters match the dark sawn-shingle house, though texture is labelled clapboard rather than shingle. Footprint fit 2.5 — front core fits the 11.2x7.2 m rectangle well, but a large part of the modelled building sits outside that footprint. Regression/detail: front openings stay regular/uneven as documented; cross-gable silhouette correct, not a plain dormer.
Identity: Probable-confident — top candidate 2.3 m from NRHP point, size/form fit the six-bay core and the neighbouring Laurel St. house was rejected; rear additions absent from Overture keep identity short of fully verified.

## Re-judge stage-5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/4.0/4.0/2.5 = 3.6
Verdict: HELD
Largest discrepancy: Two-story rear wing and both lean-tos still sit beyond the Overture footprint, which covers only the front core, so their extent remains inferred.
footprintProblem: too-small
Justification: Stage-5 fix verified — rear wing projection shrunk 4.8→3.4 m to stated one-room depth with lean-tos shortened/narrowed, unevidenced NE chimney removed and SW chimney lowered to stated 8.4 m total, texture corrected to shingle-wall for dark sawn shingles; features/materials improve 3.5→4.0. Regression check: uneven six-bay front (5 first-floor incl. door, 6 second), white shutters, pilasters/box cornice/brackets and Victorian Gothic cross-gable silhouette unchanged vs Photos 1-3; massing 3.5, openings 4.0. Held despite mean ≥3.5 because footprint fit 2.5 <3: a large modelled part remains outside the too-small footprint. Identity: probable-confident, front core fits 11.2x7.2 m rectangle 2.3 m from NRHP point, neighbour rejected.
