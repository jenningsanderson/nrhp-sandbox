---
nrhp_ref: 07000844
name: Linden Terrace
state: vermont
county: Rutland
city: Rutland
address: 191 Grove St.
gers_id: 8d0c40dd-01ba-4ee5-a00a-7eb4f3d45f1a
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Porte-cochere, wraparound
  porch columns/piers, Palladian/tripartite windows and cross-gable improve stage 3, but the 35.1x25.7
  m reassigned footprint still reads as one long hip/gable block, not a 2.5-story cross-gambrel L-plan;
  gambrel profile and polychrome slate are absent, shingles rendered as taupe clapboard, identity 175
  m from NRHP point.
lon: -72.98523352903227
lat: 43.61860898064516
eave_height_m: 6.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000844
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Porte-cochere,
    wraparound porch columns/piers, Palladian/tripartite windows and cross-gable improve stage 3, but
    the 35.1x25.7 m reassigned footprint still reads as one long hip/gable block, not a 2.5-story cross-gambrel
    L-plan; gambrel profile and polychrome slate are absent, shingles rendered as taupe clapboard, identity
    175 m from NRHP point.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
footprint_problem: 'reassigned: NRHP point ~175m south of house; chosen footprint is the large gambrel
  house at published 191 Grove St coordinates; carriage/garden houses separate, not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.98523352903227
  lat: 43.61860898064516
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002000000030174c570b3f52c0d66ab4c12ecf45403633445f0b3f52c053a005572fcf4540b3b04c640b3f52c0b23275b22fcf45403c7d4e8b0b3f52c04b8fa67a32cf4540cac16c020c3f52c0fe953a6d32cf4540009013260c3f52c0388e0efe34cf45405814c0de0e3f52c068b686ad34cf454010374cd90e3f52c039a8b34934cf4540c8f4dfde103f52c0f185240e34cf454069a78bb9103f52c0dbd9fc6431cf4540f8f47ddd0e3f52c03a3e5a9c31cf4540878153c40e3f52c0caa255d22fcf4540bd38f1d50e3f52c0592f2bb92fcf454016f1e725103f52c09ac294922fcf45407bfe0f0b103f52c0a77686a92dcf4540571124a50f3f52c0cbf044b52dcf4540a5f386a00f3f52c04e1718682dcf4540f8f47ddd0e3f52c0544a19822dcf45400a1b54d10e3f52c0c57bc49e2ccf4540991a57120f3f52c08abf37972ccf45405dd1f7640f3f52c090c4268d2ccf4540f2a7d7770f3f52c06645798b2ccf45407b18b5560f3f52c0b530b0332acf4540bd21e8c30e3f52c0562877442acf45402201fe840e3f52c091e4034c2acf4540e78c28ed0d3f52c0c79ba15d2acf4540110cd6ee0d3f52c0d80693872acf454083b6e6d80b3f52c049a8cfc42acf45403bf07be50b3f52c001f6d1a92bcf45408343b97e0b3f52c0257090b52bcf454095aeaaa80b3f52c0712f7ab82ecf454030174c570b3f52c0d66ab4c12ecf4540
  bbox:
  - -72.9854047
  - 43.6184754
  - -72.9850672
  - 43.6188047
publishable: false
---

# 07000844 — Linden Terrace

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 2.5-story cross-gambrel L-plan Shingle/Colonial Revival house (1912, Arthur H. Smith): painted wood shingles, polychrome slate gambrel, recessed wraparound porch on Doric columns/stone piers, porte-cochere, Palladian/tripartite/round windows, 1977 rear elevator tower.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 8d0c40dd score 0.0, dist 175.0m, area 697m2; evidence ['reassigned: large gambrel house at published 191 Grove St coordinates; NRHP point ~175m south']. Rejected neighbours: 7df95e3b (26, 14m), 50e7a56a (17, 23m), f2047c44 (16, 24m). Anchor = footprint ring vertex-mean (-72.98523352903227, 43.61860898064516), never
the NRHP point ([-72.98469869499996, 43.61701431400007]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned: NRHP point ~175m south of house; chosen footprint is the large gambrel house at published 191 Grove St coordinates; carriage/garden houses separate, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 95°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   6 front bays, 4 side bays, window bands [(1.0, 2.9), (4.1, 5.9)].
3. Materials/refinement: clapboard texture, wall [0.78, 0.74, 0.66], roof [0.4, 0.42, 0.46];
   eave 6.4 m, roof ridge 12.4 m, overall 12.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.5/5**
(massing_roof 2.5, openings_bays 2.5,
features 2.5, materials_color 2.5,
footprint_fit 2.5). Identity: reassigned (see footprint problem) (score 0.0, 175.0m, area 697.2m2).
Footprint problem: reassigned: NRHP point ~175m south of house; chosen footprint is the large gambrel house at published 191 Grove St coordinates; carriage/garden houses separate, not modelled.
Largest discrepancy: Long gambrel/hip mass with porch and dormers, but cross-gambrel L-plan, porte-cochere, Palladian/tripartite/round windows and recessed wraparound porch on Doric columns/stone piers are lost; windows sparse, beige instead of painted shingles/polychrome slate; reassigned footprint fit unproven in render.

Stage-5 changes, addressing that discrepancy first: Cross-gambrel wing built over the east front (cross gable with round window), porte-cochere on columns with stone piers at the centre front, Palladian window over the entrance with tripartite windows flanking, wraparound porch returns with Doric columns on stone piers along both side elevations, and regular front sash; painted-shingle wall colour darkened against the polychrome-slate gambrel. Reassigned-footprint identity remains flagged as before.
Generic fenestration regression also fixed where present: documented
front/side bay counts restored (they were swapped on E/W fronts), a single
centre door instead of twin generic doors on even-bay fronts, and regular
narrower sash. Clean final `sculpt.py` (no stage parameter, no superseded
geometry); `candidate.gltf` == `rounds/stage-5.gltf`, package rebuilt with
`build-sculpting-package`. Regression/detail pass vs stage 3: rendered
stage-5 candidate compared with the stage-3 render and nomination
text/photos; overlay roofs that produced a jumbled silhouette were removed
where they appeared, no unevidenced signature detail added, regular
window/bay rhythm retained. **Verdict pending independent re-judge;
stage-3 scores above kept, no new score claimed, status remains held.**
Full judge record in `JUDGE.md`.
