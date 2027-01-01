---
nrhp_ref: '95000719'
name: Taylor County Courthouse
state: georgia
county: taylor
city: Butler
address: Main St.
gers_id: dc47b7d5-386a-4bd9-af71-6f6786f05c3d
overture_version: 4
status: finished
held_reason: null
lon: -84.23739096470588
lat: 32.55720324705882
eave_height_m: 7.6
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000719.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000719.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000719
sculpt: sculpt.py
anchor:
  lon: -84.23739096470588
  lat: 32.55720324705882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000081fe8c1c330f55c07172bf435147404010012c97320f55c09590590751474040e0efbcf9320f55c0a8bf03a84e474040936fb6b9310f55c0550960144e474040b7ec10ff300f55c008b4cfbe4d4740401d9e149c300f55c0dd42572250474040236184952f0f55c0e3bd0fac4f474040e243e44f2f0f55c089e29f6351474040532dd8fc2e0f55c0295e656d5347404011aedbfb2f0f55c0cfe451e053474040f4c5de8b2f0f55c07a223e66564740408e70ff36300f55c09ef820ba564740405e8a0684310f55c0fde6b45d574740400411f3f6310f55c0873254c55447404051bf0b5b330f55c028e2636655474040809fcc9a330f55c0ab6a93d45347404021f3b7f3330f55c0e2410ea55147404081fe8c1c330f55c07172bf4351474040
  bbox:
  - -84.2375459
  - 32.5570601
  - -84.2372429
  - 32.5573537
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000719 — Taylor County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 4/4/4/4/5 = 4.20 PASS.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1935 Neoclassical/Colonial Revival, two-story brick, cross plan and cross-gable asphalt roof, identical west/east monumental pedimented porticos with round plain-capital columns and pilasters, quoins, central second-story windows with semi-elliptical fanlights, keystones, limestone pedimented entrances, north/south side wings pedimented with paired pilasters, 6/6 sash with lintels besides arched windows, beltcourses below first-story and above second-story windows, Colonial Revival cupola/clock tower (Photos 1-4 viewed).

## Match decision

Chosen GERS `dc47b7d5-386a-4bd9-af71-6f6786f05c3d` v4, score 115.0, dist 0.0 m,
area 543.0 m², sources OpenStreetMap, Microsoft ML Buildings. score 115.0 point-in-footprint + exact name, margin 90 over Butler Post Office; outline is an exact cross (E-W arm 26.0x13.1m, N-S arm 12.2x30.6m) matching cross plan. Identity certain.
Anchor = footprint ring vertex-mean (-84.23739096470588, 32.55720324705882), never the NRHP point
(-84.23742808599997, 32.55719288700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -15°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower details as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 4/4/4/4/5 = 4.20 PASS. Largest discrepancy: west/east porticos shallow (columns at facade plane); cupola simplified.
5. Fix (stage-5, = candidate): porticos project ~1.8 m: columns moved out, porch floors, entablature/pediment roofs extended; cupola corner pilasters + band added. Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 7.6 m / total 16.2 m from nomination form and photo
proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.32, 0.26, 1], ROOF [0.28, 0.28, 0.3, 1],
texture brick. Gaps/inference: Cupola height from photo proportion; small six-sided police building on NW lawn is a separate resource, not modelled. Interior courtroom/balcony not modelled.
Unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — georgia/taylor/95000719

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga14 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: monumental west/east porticos are shallow — columns sit essentially at the facade plane instead of projecting with depth as in Photos 1-3 — and the cupola/clock tower is simplified
footprintProblem: none

Section 7 + Photos 1-4 viewed. Two-story brick cross plan with cross-gable roof, identical pedimented west/east porticos with four round columns each, pedimented north/south side wings, quoin piers, beltcourses below first-story and above second-story windows, arched central second-story windows, regular 6/6 sash bays, pediment oculi and Colonial Revival cupola with clock discs all read correctly. Red brick/dark asphalt palette correct in spec. Footprint score 115, point-in-footprint with exact name, exact cross outline (E-W 26.0x13.1 m, N-S 12.2x30.6 m) matches the documented cross plan; six-sided police building correctly excluded as a separate resource.
Regression/detail check: bays regular and symmetric on all arms, cupola silhouette correct (not a spire/statue), one chimney, no signage invented.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga14 Section 7 and Photos 1-4, rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: cupola/clock tower remains simplified versus Photos 1-3 and portico columns are plain, without capital detail
footprintProblem: none

Stage-5 fix verified: west/east monumental porticos now project about 1.8 m with columns moved out, porch floors and extended entablature/pediment roofs, reading with proper depth in render; cupola corner pilasters and band added. Brick cross plan/cross-gable roof, identical pedimented porticos, north/south pedimented wings, quoin piers, beltcourses, arched central windows, regular 6/6 bays, pediment oculi and clock discs match evidence. Footprint score 115, point-in-footprint, exact name and exact cross outline; six-sided police building correctly excluded.
Regression/detail check: bays regular/symmetric on all arms, cupola silhouette correct (not spire/statue), one chimney, no signage invented; no regression vs stage-3.
