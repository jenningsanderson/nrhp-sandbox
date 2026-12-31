---
nrhp_ref: '100006222'
name: Green Mountain Cottage
state: vermont
county: Rutland
city: Mount Holly
address: 61 Church St.
gers_id: 45581937-6ac5-4447-8bcb-538204fa3efb
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Pedimented fanlight
  entry, regular five-bay shuttered sash filling the blank porch wall, dormers and porch columns fix stage-3
  fenestration; still held because it remains a generic 23.7x12.0 m long gable farmhouse with little evidenced
  Colonial Revival tourist-house detail, on a reassigned footprint 148.4 m from the NRHP point, barn not
  modelled.
lon: -72.81996486666667
lat: 43.41501396666666
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006222
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Pedimented fanlight
    entry, regular five-bay shuttered sash filling the blank porch wall, dormers and porch columns fix
    stage-3 fenestration; still held because it remains a generic 23.7x12.0 m long gable farmhouse with
    little evidenced Colonial Revival tourist-house detail, on a reassigned footprint 148.4 m from the
    NRHP point, barn not modelled.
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
footprint_problem: 'reassigned: NRHP point ~160m east; chosen footprint inside NRHP polygon at published
  coordinates; barn separate'
sculpt: sculpt.py
anchor:
  lon: -72.81996486666667
  lat: 43.41501396666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000073de5a817c3452c0df7e0a911db54540dfc897ab7a3452c0affa6d991db54540dfc897ab7a3452c0cddfcecf1eb545409f419eb8773452c09d5b32d81eb5454087ffcfbc773452c09636662321b545405b9c8c857c3452c0c5ba021b21b5454073de5a817c3452c0df7e0a911db54540
  bbox:
  - -72.8201002
  - 43.4149648
  - -72.8198072
  - 43.4150738
publishable: false
---

# 100006222 — Green Mountain Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- c.1853 farmhouse converted 1880s to tourist house (Green Mountain Cottage), Colonial Revival alterations, house + period barn listed; north side of Church St, Belmont. Nomination PDF not digitized; form from published summary + footprint.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 45581937 score 27.6, dist 148.4m, area 222m2; evidence ['polygon-overlap 0.92']. Rejected neighbours: d0295ed7 (18, 159m), 797ae700 (0, 246m). Anchor = footprint ring vertex-mean (-72.81996486666667, 43.41501396666666), never
the NRHP point ([-72.81800653079634, 43.41475746299762]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: reassigned: NRHP point ~160m east; chosen footprint inside NRHP polygon at published coordinates; barn separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 1°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.7), (3.8, 5.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 5.8 m, roof ridge 9.0 m, overall 9.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.6/5**
(massing_roof 3, openings_bays 2.5,
features 2.5, materials_color 2.5,
footprint_fit 2.5). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged) (score 27.6, 148.4m, area 222.4m2).
Footprint problem: reassigned: NRHP point ~160m east; chosen footprint inside NRHP polygon at published coordinates; barn separate.
Largest discrepancy: Generic long gable farmhouse with porch; Colonial Revival tourist-house alterations and period detail not evidenced, front windows sparse/blank porch wall, and reassigned footprint 148m from NRHP point leaves identity dependent on polygon/address convergence.

Stage-5 changes, addressing that discrepancy first: Colonial Revival tourist-house front made legible: pedimented centre entry with fanlight and sidelights behind the broad porch, regular five-bay sash with shutters on both levels (filling the blank porch wall), three front dormers, trim corner boards and porch columns emphasised; reassigned-footprint identity remains flagged as before, barn separate.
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
