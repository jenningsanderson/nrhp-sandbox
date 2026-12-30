---
nrhp_ref: '77000399'
name: Ross, Gov. William H., House
state: delaware
county: sussex
city: Seaford
address: N of Seaford on Market St.
gers_id: 1708a8a6-bdb6-44a6-88a9-c70ef7129bc0
overture_version: 2
status: held
lon: -75.61790768333333
lat: 38.6548635
eave_height_m: 6.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000399
anchor:
  lon: -75.61790768333333
  lat: 38.6548635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004e78ae948ae752c016325706d55343406be745378ce752c09367a89bd553434088b839958ce752c0a6684018d35343404781f4038de752c03c629923d0534340f471c8618be752c0bf2c488ecf53434036c016058be752c0faf609fbd15343404e78ae948ae752c016325706d5534340
  bbox:
  - -75.6179819
  - 38.6547716
  - -75.6178333
  - 38.6549563
footprint_problem: too-small
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional: park-centroid point, too-narrow
  footprint'
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity assumptive/provisional: park-centroid point,
    too-narrow footprint'
  sculptor_agent: 8db8abf3-b3b5-440b-8cc6-2090272ab8c6
  judge_agent: 7dcc6106-2f7d-469f-ac42-57a23520434b
  fix_agent: 577ac490-e169-4b79-9b9b-2ebabc4efd81
  rejudge_agent: c851b750-fdb6-4e8c-8062-801fa06c1f27
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000399 — Ross, Gov. William H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7 p.3; Photos pp.1-4 (facade from south p.1, west end wall p.3). Form: Brick Italianate H-plan villa compressed to footprint: two 2-storey gable-front side blocks with round-headed windows/shutters, central block, 3-storey tower with plain cap + weathervane (spire gone), 3-bay arched verandah, balcony over entry, bracketed eaves, brick chimneys.
Full quoted specifics are in the `sculpt.py` docstring. No Mapillary used
(NPS photos sufficient for principal elevations; unseen elevations follow
documented bay rhythm and are labelled inference there).

## Match decision

Chosen 1708a8a6-bdb6-44a6-88a9-c70ef7129bc0 v2, score 36.2, dist 33.8 m, area 168.0 m2, polygon-overlap 1.00. Rejected b192e13a garage / 69cebf9e shed / 72b75f71 garage / 258f85a6 house (all score 30, 252-278 m south, in nominated 11.83-acre polygon) as outbuildings/other buildings. Identity assumptive/provisional: footprint 9x19 m rectangle is shallower than full H-plan and long axis NNE vs text south facade; frame wing back + brick garage east not modelled. Anchor unverified.
Anchor = footprint ring vertex-mean (-75.61790768333333, 38.6548635), never the NRHP point
[-75.61756833927952, 38.65516256884183]. Overture release 2026-12-16.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None, height 2.2166757583618164.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays, dormers/chimneys/porch/tower
   features per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), cornices/bands,
   brackets/shutters/awnings as documented.

Heights: eave 6.8 m, total 11.4 m. Side-block eave 6.8/ridge 9.3m, tower cap 11.4m from Photo p.1 proportion (two-storey blocks + three-storey tower); Overture height 2.22m bogus for this building, not used.
Uncertainties: too-narrow/partial H-plan; orientation vs text south facade unresolved; see match decision. Status held pending
independent judge (finalize sets finished/held).

## Stage 5 fix round
Addressed judge points within the unchanged footprint (its size/orientation
vs the full H-plan/south facade remains the unresolved largest discrepancy):
tower moved left-of-centre against the west block with plain near-flat cap
(pyramid removed), west block paired windows / east block triple narrow
windows both floors, three central upper windows over the verandah, verandah
rebuilt as open 3-bay arcade with architrave, columns and railing panels
(filled arch panels removed), balcony moved over the tower door, central
chimney added, central roof ridge along facade, wall colour lightened to
near-whitewashed brick. Render checked vs Photo p.1; central/east upper
windows partly occluded in isometric render but present in geometry.

## Judge reviews

# Judge — 77000399 Ross, Gov. William H., House (independent, did not sculpt)

Final scores: 3.0/3.0/3.0/3.0/2.0 = 2.8
Verdict: HELD
Largest discrepancy: 9x19 m footprint is too narrow/shallow for the full H-plan villa and its long axis runs NNE versus the documented south facade, forcing a compressed, reoriented H-plan.
footprintProblem: too-small

- Massing/roof 3.0: Two gable-front side blocks, central block, 3-storey tower and verandah recognisable from photo p.1, but tower is centred whereas photo shows it left-of-centre against the left block, and tower cap is pyramidal versus plain near-flat cap.
- Openings/bays 3.0: Round-headed windows throughout, but both side blocks get paired windows — photo shows paired left and triple narrow windows right, with three central upper windows over the verandah; verandah arches read as filled black triangles.
- Features 3.0: Balcony over entry, bracketed eaves, shutters, chimneys, canopy and weathervane/lightning rod present; verandah railing missing and balcony follows the misplaced central tower.
- Materials/color 3.0: Brick texture with pale tan-pink palette approximates the light brick in photos pp.1,3, though redder/darker than the near-whitewashed facade shown.
- Footprint fit 2.0: 168 m2 rectangle, 33.8 m from NRHP point, shallower than H-plan; frame rear wing and brick garage unmodelled; orientation unresolved.
- Identity: Assumptive/provisional — polygon overlap 1.00 and other candidates are outbuildings 250 m+ south, but size/orientation mismatch leaves identity unconfirmed; anchor unverified.

## Re-Judge (independent, stage-5; did not sculpt or fix)
Re-Judge scores: 3.5/3.5/3.5/3.5/2.0 = 3.2
Verdict: HELD
Largest discrepancy: 9x19 m footprint remains too narrow/shallow for the full H-plan villa and its NNE long axis still contradicts the documented south facade, forcing a compressed, reoriented H-plan.
footprintProblem: too-small

Stage-5 did NOT fix the initial largest discrepancy (footprint size/orientation unchanged, as README states), but fixed the secondary defects: tower now left-of-centre against the west block with plain near-flat cap and weathervane (Photo p.1), west block paired / east block triple narrow round-headed windows both floors, three central upper windows over the verandah in geometry (partly occluded in the isometric render), verandah rebuilt as open 3-bay arcade with columns, architrave and railing (no filled arch panels), balcony over tower door, central chimney added, wall lightened to near-whitewashed brick. Massing/openings/features/materials each 3.5 — recognisable Italianate villa, regular bay rhythm, no complexity without evidence; held solely by footprint fit 2.0 (168 m2, frame rear wing and brick garage unmodelled, identity assumptive, anchor unverified). Fresh render of candidate.gltf (= rounds/stage-5.gltf) checked vs Photo p.1.
