---
nrhp_ref: '98001429'
name: Laurel Glen Mausoleum--Laurel Hall
state: vermont
county: Rutland
city: Shewsbury
address: VT 103, 0.5 mi. SE of Cuttingsville
gers_id: 64fd6675-09b8-4a0e-a014-8e767a9ce589
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Offset pavilion/bay,
  wraparound porch, tower balconies, green laurel frieze and four chimneys fix stage-3 features with regular
  sash; still held because Queen Anne asymmetry is regularized into a symmetric 24.1x17.8 m hip block,
  tower reads small, and mausoleum/conservatory/cottage are not modelled.
lon: -72.87957119166667
lat: 43.48495820833333
eave_height_m: 8.0
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001429
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Offset pavilion/bay,
    wraparound porch, tower balconies, green laurel frieze and four chimneys fix stage-3 features with
    regular sash; still held because Queen Anne asymmetry is regularized into a symmetric 24.1x17.8 m
    hip block, tower reads small, and mausoleum/conservatory/cottage are not modelled.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: footprint is Laurel Hall; mausoleum/conservatory/caretaker cottage separate, not modelled
sculpt: sculpt.py
anchor:
  lon: -72.87957119166667
  lat: 43.48495820833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000061866b5a4e3852c03afb14110fbe45406fd003c4493852c04a46297c11be45408712d2bf493852c074c5d67d11be4540e63114c1493852c08602b68311be4540e02c25cb493852c0d92e23ab11be4540e6481dd3493852c0f19e03cb11be45409361cbe1493852c0a301bc0512be4540335992f2493852c09120014812be45409fb0c4034a3852c0d33da18d12be4540816907124a3852c032a2fec412be45401c45d61a4a3852c09d103ae812be4540ce797c314a3852c0d223fc4113be45402794cf3c4a3852c0388d486f13be45401b8af1504a3852c00865d0bf13be4540dac875534a3852c00260e1c913be45400fae25894a3852c0ae75f39e14be4540bcc6d3974a3852c060d8abd914be454051cbc5ce4a3852c01f2b9db415be454045aaded04a3852c0c52753bb15be4540c843dfdd4a3852c0d18d55ef15be4540747396fe4a3852c05acd847016be454037d9ab344e3852c007a74fbc14be45406777ed774d3852c0c71f56c911be454096c73fd84e3852c0df7bc91011be454061866b5a4e3852c03afb14110fbe4540
  bbox:
  - -72.8798123
  - 43.4848348
  - -72.8795013
  - 43.4850598
publishable: false
---

# 98001429 — Laurel Glen Mausoleum--Laurel Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Laurel Hall: Queen Anne/Stick-Eastlake summer house, wood-frame clapboard 2.5 stories, marble foundation, hipped cedar roof, asymmetrical projections, central 3-story square tower pyramidal roof + balconies, wraparound porch, dormer gables, four brick chimneys, laurel-bough frieze (green accent).
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 64fd6675 score 90.0, dist 0.0m, area 354m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: e39ae82e (0, 256m), d6ff6ee1 (0, 231m). Anchor = footprint ring vertex-mean (-72.87957119166667, 43.48495820833333), never
the NRHP point ([-72.87979374299994, 43.48486695400004]). Identity: confident.
Footprint problem: footprint is Laurel Hall; mausoleum/conservatory/caretaker cottage separate, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 20°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   6 front bays, 4 side bays, window bands [(1.1, 3.8), (5.0, 7.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.45, 0.34, 0.26];
   eave 8.0 m, roof ridge 12.2 m, overall 15.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 3.0/5**
(massing_roof 3.0, openings_bays 3.0,
features 3.0, materials_color 3.0,
footprint_fit 3.0). Identity: confident (point-in, score 90.0).
Footprint problem: footprint is Laurel Hall; mausoleum/conservatory/caretaker cottage separate, not modelled.
Largest discrepancy: Hip roof, central tower, dormers and front porch are present, but the asymmetrical Queen Anne projections are regularized into a symmetric 24.1x17.8 m block, wraparound porch is front-only, tower balconies and laurel-bough frieze absent, and only two of four brick chimneys are modelled; mausoleum/conservatory/cottage not modelled.

Stage-5 changes, addressing that discrepancy first: Asymmetry restored: offset projecting gabled pavilion and bay on the front elevation, wraparound porch extended along both side elevations to join the front porch, tower balconies (slabs + rails) at two levels, green laurel-bough frieze band with disc ornaments under the eave on all elevations, and two additional brick chimneys for the documented four; regular narrower sash.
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
