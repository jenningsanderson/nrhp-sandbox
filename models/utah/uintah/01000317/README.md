---
nrhp_ref: 262351
name: Smith, Francis 'Frank' and Eunice, House
state: utah
county: uintah
city: Vernal
address: 1847 N 3000 W
gers_id: ed0af209-69ab-4643-b012-f1cb4a44b78f
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.58708921666668
lat: 40.47322568333333
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000317
anchor:
  lon: -109.58708921666668
  lat: 40.47322568333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b53bffd192655bc0ba201109953c4440b407b53a94655bc055e5d6ff943c4440fccd1f2e94655bc0e6835440903c4440b0986c9791655bc0877b1b51903c444098569e9b91655bc0204e16ad923c4440af1f07ca92655bc0204e16ad923c4440b53bffd192655bc0ba201109953c4440
  bbox:
  - -109.5871722
  - 40.4731522
  - -109.5870112
  - 40.4732982
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 01000317 — Smith, Francis 'Frank' and Eunice, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Smith House (1913-14): two-story hipped-roof foursquare-variant brick house on stone foundation, Prairie School influence; central two-story foursquare surrounded on three sides by single-story hipped-roof bungalow portion, wide eaves with grooved planking and stylized dentils, brick stringcourse, full-width east front porch on four brick columns, brick box bay into porch, central brick chimney, hipped dormer rear. Contributing cellar/coop outbuildings not modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 7.6 m, 166 m2, 13.6x16.1 m; size/form convergent with foursquare+wrap; second candidate 18.5 m north rejected as separate building. Score 32.4 (<34) so identity held.
Anchor = footprint ring vertex-mean (-109.58708921666668, 40.47322568333333), never the NRHP
point [-109.58724049599999, 40.47326357900005]. Footprint 165.8 m2, dist 7.6 m,
score 32.4, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 6.4 m, total 8.6 m. Eave 6.4/ridge 8.6 m from two-story foursquare photo proportion; Overture height 3.3 m is ML single-story read, rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

full-width east porch clarified (concrete deck, four enlarged brick columns, box bay with front+side sash projecting into porch); Prairie dentils under wrap and foursquare eaves; stringcourse at story break; regular upper sash. Central 2-story foursquare + 1-story hip wrap on three sides now reads. Footprint score-held note unchanged. Regression/detail: no new massing, detail at documented eaves/porch only.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 01000317 Smith, Francis 'Frank' and Eunice, House (uintah, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 4/5
- Footprint fit: 3/5

Final scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: Wrap-around single-story hipped portion and full-width east porch on four brick columns/box bay are weak; Prairie dentils, grooved eaves and stringcourse absent.
footprintProblem: unsure-match

## Fix instructions (next round)

- Confirm nearest footprint (score 32.4, just below bar).
- Clarify central 2-story foursquare surrounded on three sides by 1-story hip-roof wrap; wide eaves.
- Porch columns, brick box bay into porch, stringcourse, central chimney, rear hipped dormer; regular openings.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: Wrap-around single-story hipped portion reads, but full-width east porch on four brick columns/box bay and Prairie dentils/grooved eaves/stringcourse remain token.
footprintProblem: unsure-match
Regression check: Stage 5 porch/dentil marks are regular and evidence-based, no regression; still below legibility bar.
