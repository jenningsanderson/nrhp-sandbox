---
nrhp_ref: '82001709'
name: Holbrook, Deacon John, House
state: vermont
county: Windham
city: Brattleboro
address: Corner Linden & Chapin Streets NE
gers_id: 7eaaa416-f7de-456f-b7e4-2770b66995cd
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified: L-plan
  restored with lower ell and open notch, invented central bay removed, three-pediment Ionic entrance
  porch, right-bay entrance, flush-board pediment/sunburst. Still held: sunburst/fanlight barely legible,
  ell fenestration sparse, porch pediments read as dark slabs.'
lon: -72.56347974166667
lat: 42.855228325000006
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001709
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified:
    L-plan restored with lower ell and open notch, invented central bay removed, three-pediment Ionic
    entrance porch, right-bay entrance, flush-board pediment/sunburst. Still held: sunburst/fanlight barely
    legible, ell fenestration sparse, porch pediments read as dark slabs.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: assumptive nearest 7m; L-plan/porch inside outline
sculpt: sculpt.py
anchor:
  lon: -72.56347974166667
  lat: 42.855228325000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000346cefae0e2452c063dbfd85796d454046a9ceb40e2452c00962eaf8796d45402d4723fa102452c08683ceb5796d45401b0a44f4102452c033fb3c46796d45403246da7c122452c0a4124317796d454008991a57122452c0053b59c5766d4540aa656b7d112452c0dbe9bde7766d4540e50aef72112452c03b0c9c22766d4540bddccc8d0e2452c01d210379766d45402e39ee940e2452c0f95e8dfd766d454088b201220e2452c04658f90a776d454028c1d1440e2452c01b159392796d4540346cefae0e2452c063dbfd85796d4540
  bbox:
  - -72.5636284
  - 42.8551677
  - -72.5633626
  - 42.8552848
publishable: false
---

# 82001709 — Holbrook, Deacon John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Deacon John Holbrook late Federal house: L-shaped wood frame clapboard slate gable roof 2.5 stories, entrance porch with three open pediments on Ionic columns, flush-board pedimented gable sunburst, 9/9 sash, shell fanlight.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 7eaaa416 score 33.4, dist 6.6m, area 221m2; evidence ['dist 6.6m']. Rejected neighbours: b88cbfd4 (25, 15m), 5609e93a (22, 18m). Anchor = footprint ring vertex-mean (-72.56347974166667, 42.855228325000006), never
the NRHP point ([-72.56329141199996, 42.855285338000044]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 7m; L-plan/porch inside outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 5°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.0, 3.0), (4.2, 6.2)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.8 m, roof ridge 10.4 m, overall 10.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.9, HELD): L-plan is filled to a 21.1x11.9 m rectangle; the signature entrance porch with three open pediments on Ionic columns is a flat slab porch with rail, an invented full-height central bay box protrudes from the front, and the flush-board pediment sunburst, shell fanlight and right-bay entrance are absent (door is centred).

Fix applied: L-plan restored: gable-front main block plus lower west ell, notch left open instead of a filled 21.1x11.9 m rectangle; invented full-height central bay box removed; entrance porch rebuilt with three open pediments on paired Ionic columns, right-bay entrance with shell fanlight, flush-board pediment panel with sunburst disc in the front gable.
