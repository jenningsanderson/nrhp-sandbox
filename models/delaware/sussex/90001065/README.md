---
nrhp_ref: '90001065'
name: Bridgeville Public Library
state: delaware
county: sussex
city: Bridgeville
address: 210 Market St.
gers_id: a76f6a21-e308-43b4-93aa-07bc99430443
overture_version: 2
status: finished
lon: -75.602326725
lat: 38.7434243
eave_height_m: 4.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001065
anchor:
  lon: -75.602326725
  lat: 38.7434243
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002f59cb538ce652c0e46c95bb2a5f4340ff44c07c8de652c03eb896242a5f4340887082258de652c0b608d682285f4340c9bb348f8de652c08023264d285f4340c415061b8de652c0e1794e1f265f4340cbadff298be652c0e0bbcd1b275f434042823d818be652c0fd2a65be285f43402ab39cdf8be652c0d982948e285f43402f59cb538ce652c0e46c95bb2a5f4340
  bbox:
  - -75.6023901
  - 38.7433509
  - -75.6022439
  - 38.7434916
publishable: true
held_reason: null
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 52295190-afce-4a8a-83b8-0cff298aad33
  judge_agent: 645464d1-6c04-4f44-99cc-0a3729d12ab8
  fix_agent: a3bd578e-5ca8-4a74-a840-bcc83e9672d1
  rejudge_agent: 15662a14-0e33-4f7f-a157-e9aa592fdb4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001065 — Bridgeville Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 pp.1-2 + Photos pp.1,3,5 viewed (interior p.7). 'three-bay, one and one-half story, frame, gable-roofed (gable front), center entrance, Gothic-influenced building. To the west there is a one-story, gable-roofed wing; to the rear (North) there is a one-story gable-roofed addition and a one-story shed-roofed addition; to the front there is a two-story, gable-roofed bell tower and a gable-roofed Colonial Revival open portico with square supports.' 'roof is steeply pitched...asphalt shingles...exposed, clipped rafter ends...Windows in the original block and the west wing are Gothic-arched, two-over-two...arch heads contain louvered vents...main door...multi-panelled, wood double door...aluminum siding...brick foundation.' Photos: pale siding, dark shutters, flush centre bell tower with triple lancet/louvered upper window, portico on square posts, Gothic windows flanking door, four windows east side.

## Match decision

Top candidate chosen: score 39.8, dist 0.2 m, area 116.8 m2, T-shaped footprint (front block 10.9 m wide, rear stem 6.5 m) at NE corner of Market/Laws. Neighbours 5e2a1ac8 (152.3 m2, 15.1 m NE) and 8fa3b470 (281.9 m2, 17.7 m NW) rejected as adjacent houses. Identity confident by point-on-footprint + corner siting. Footprint problem: west wing/rear additions are only partly captured (T stem is narrower than main block; east rear notch) - modelled within outline, splits inferred.
Chosen GERS a76f6a21-e308-43b4-93aa-07bc99430443 v2, score 39.8, dist 0.2 m,
area 116.8 m2, Overture height 4.512868881225586, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None, evidence ['dist 0.2m'].
NRHP point [-75.60237883699995, 38.74344997600008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.602326725, 38.7434243), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands and
   documented features; lettering not modelled.

Heights: eave 4.6 m, total 10.2 m. Eave 4.6 m / main ridge 9.4 m / bell-tower gable 10.2 m from steep-pitch proportions Photos pp.1,3; Overture height 4.51 m approx eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments. Status held pending
independent judge.

## Stage 5 (fix, 2026-12-30)
Judge largest discrepancy addressed: bell tower narrowed 3.2→2.4 m, made flush with the front face (v=-6.9), and lowered (walls 8.6→7.4 m, gable 10.2→8.8 m) so it reads as a narrow tower inset in the front gable below the 9.4 m main ridge, per Photos 1-3; tower lancet/side lancets/stage band resized to match. Related: east shed-roof shoulder removed — main gable roof now spans the full front width centred on the tower (u=1.1) with a lower narrower rear-stem roof, restoring the clean symmetric three-bay gable front; front shutters are now pairs flanking each Gothic window; rear chimney lowered 9.8→9.2 m, total height 9.4 m. Regression: Gothic openings regular, portico unchanged. Render viewed: tower inset below main ridge. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 90001065 Bridgeville Public Library (independent, did not sculpt)

Final scores: 3.5/3.5/3.0/4.0/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Bell tower is a bulky block whose gable ridge (10.2 m) rises above the main ridge (9.4 m), whereas photos show a narrow flush tower inset in the front gable below the main ridge.
footprintProblem: too-small

Justification: Massing/roof 3.5 — steep gable-front main block, one-story west wing and rear stem/additions are present, but the east front shoulder with shed roof makes the front block asymmetric versus the clean three-bay gable front in Photos 1-3. Openings/bays 3.5 — Gothic-arched windows flanking the centre double door, west-wing front window and four east-side windows match Sec.7/photos. Features 3.0 — portico on square posts, tower triple-lancet/louvered window and stage band present, but tower bulk/height is the wrong silhouette, shutters are single dark slabs rather than pairs, and clipped rafter ends are only an eave band. Materials/color 4.0 — pale siding, dark asphalt-shingle roof and dark shutters match photos. Footprint fit 3.0 — T footprint is the right building and model stays broadly within it, but west wing/rear additions are only partly captured and portico/tower project beyond the outline, with splits inferred. Regression/detail: Gothic openings are regular; tower detail is the silhouette error.
Identity: Confident — point essentially on the T footprint at the Market/Laws corner, neighbouring houses rejected; gable-front form with flush tower and portico matches photos.

## Re-judge stage-5 (R6, separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.5/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: T footprint only partly captures west wing/rear additions; portico/tower project beyond outline with splits inferred.
footprintProblem: too-small
Justification: Stage-5 fix verified in render (candidate=stage-5) vs Photos 1-3: bell tower now narrow (2.4 m), flush and inset in front gable with peak 8.8 m below 9.4 m main ridge (was bulky block above ridge); east shed shoulder removed restoring clean symmetric three-bay gable front centred on tower; front shutters now pairs; triple-lancet/stage band/portico on square posts/Gothic windows flanking double door retained, no regression in openings or materials. Footprint remains too-small at 3.0 but meets gate. Identity: confident — point on T footprint at Market/Laws corner, form matches photos.
