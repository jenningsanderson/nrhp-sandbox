---
nrhp_ref: '78000243'
name: Palmer, Thomas H., House
state: vermont
county: Rutland
city: Pittsford
address: SE of Pittsford on U.S. 7
gers_id: d81c5043-67b4-425d-a1af-4d6c2176505e
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Cross-gable/bay
  and narrower dark sash fix the stage-3 facade omission with no fenestration regression, but house+ell
  still fill one near-square full-height block: the east wood ell is a partition/material overlay, not
  a lower separate mass, and the pedimented cross-gable/bay porch reads small against the 11.1x10.2 m
  rectangle.'
lon: -73.00946881875
lat: 43.70069165
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000243
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Cross-gable/bay
    and narrower dark sash fix the stage-3 facade omission with no fenestration regression, but house+ell
    still fill one near-square full-height block: the east wood ell is a partition/material overlay, not
    a lower separate mass, and the pedimented cross-gable/bay porch reads small against the 11.1x10.2
    m rectangle.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: ell merged in footprint outline
sculpt: sculpt.py
anchor:
  lon: -73.00946881875
  lat: 43.70069165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d5aeaeaf9a4052c0ad646c8dadd9454076a911fa994052c03556ac2bb0d945401c8fbeee994052c0db807456b0d94540525d65129a4052c0cf76966ab0d94540f36b35359a4052c02fade17db0d94540221ee4509a4052c03be5d18db0d94540106b3bb79a4052c05888b3c7b0d9454010b056ed9a4052c0db38bde6b0d9454051b6ed209b4052c0346a1904b1d94540abd0402c9b4052c046a7f809b1d94540f80ec86f9b4052c005148f30b1d94540fe41c9899b4052c0e7ccd13eb1d945404bc56b039c4052c028ea7184b1d945407a01518b9c4052c0e8a4f78dafd9454003e55bc49c4052c0facd69bbaed945400f0643c29c4052c0d04ebcb9aed94540d5aeaeaf9a4052c0ad646c8dadd94540
  bbox:
  - -73.0095683
  - 43.7006089
  - -73.0093953
  - 43.7007299
publishable: false
---

# 78000243 — Palmer, Thomas H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1832 Thomas H. Palmer House: 2.5-story 5-bay brick, gable roof, marble foundation, central 2-story bay with pedimented cross gable + bay window over open entry porch on square posts, 6/6 sash marble splayed lintels, louvered shutters, 2-story wood ell east.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen d81c5043 score 37.2, dist 2.8m, area 112m2; evidence ['dist 2.8m']. Rejected neighbours: c68c4b75 (29, 11m), 4085f5cb (0, 264m). Anchor = footprint ring vertex-mean (-73.00946881875, 43.70069165), never
the NRHP point ([-73.00946529899994, 43.70058863700007]). Identity: matched (score>=34).
Footprint problem: ell merged in footprint outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 159°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.9), (4.1, 6.0)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.8/5**
(massing_roof 2.5, openings_bays 3.0,
features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: matched (score 37.2, 2.8m).
Footprint problem: ell merged in footprint outline.
Largest discrepancy: House+ell merged into one near-square 11.1x10.2 m rectangle with a plain gable roof: the central pedimented cross-gable over the 2-story bay/entry porch that defines the photo facade is absent (flat-roofed bay box + small porch instead), the 2-story wood east ell is not partitioned, and side windows are oversize dark slabs vs 6/6 sash with marble splayed lintels.

Dedupe note: 78000243 also appears in `judge-rutland-a.json` (HELD, mean 2.5, largest discrepancy: Gable house with chimneys and entry bay present, but central 2-story bay/pedimented cross-gable and bay window over porch are distorted, 5-bay 6/6 sash with marble lintels/shutters sparse, east wood ell lost, beige instead of brick/marble.); fixed once in this tranche, addressing both judges' shared cross-gable/ell/fenestration discrepancy.

Stage-5 changes, addressing that discrepancy first: Central pedimented cross-gable built over the two-story front bay/entry porch (gable roof, pediment arch window, two regular bay sash levels with marble lintel strips over the five front bays); east wood ell partitioned as a cream clapboard segment with its own lower gable roof and regular sash, separated by a trim partition strip; glazing/shutters darkened (accent) with marble foundation/cornice in trim and brick chimneys in wall material, so brick/marble/wood-ell materials read separately.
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
