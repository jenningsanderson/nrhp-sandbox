---
nrhp_ref: '98000231'
name: Hooper, William, School (Former)
state: north-carolina
county: new_hanover
city: Wilmington
address: 410 Meares St.
gers_id: b55a26ea-bcb7-4401-a6d4-fb9384cacd71
overture_version: 2
status: finished
held_reason: null
lon: -77.94234529375001
lat: 34.22151048125
eave_height_m: 10.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000231
  substitute_source: https://files.nc.gov/historic-preservation/nr/NH1636.pdf
sculpt: sculpt.py
anchor:
  lon: -77.94234529375001
  lat: 34.22151048125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000004ad7a7774c7c53c0ac5f9fef5d1c4140bb33c97e4c7c53c02967de605e1c4140ace3f8a1527c53c0caee13515d1c41403b87d79a527c53c0e2a6abe05c1c41401dc7b4db537c53c083424ea95c1c41400540cba9537c53c055ca2198591c4140b8bfc469527c53c0b42e7fcf591c4140dcf4673f527c53c056bcec32571c414072ba76b3507c53c06e5adf76571c41409b221ba3507c53c01b1a0577561c41400ed0c7c64d7c53c0e51ab0f5561c41401a08b8d64d7c53c0bbdd81f0571c4140862007254c7c53c07a782a3b581c4140b5e9be524c7c53c07810960c5b1c41405127ea164b7c53c042b51c435b1c414015b078454b7c53c04d8578245e1c41404ad7a7774c7c53c0ac5f9fef5d1c4140
  bbox:
  - -77.9426183
  - 34.2213887
  - -77.9420831
  - 34.2216302
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: cbe3c195-d8e2-49ac-89f8-336634efa8ba F4
  rejudge_agent: 5f984d42-1e68-470d-830c-0070d81bf465 RJ4 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000231 — Hooper, William, School (Former)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. NC HPO nomination extract (NH1636): 1914 two-story Classical Revival brick school on raised basement, terra-cotta trimmings, front entrance on Meares St (south, +v), side entrances Fourth/Fifth, classically inspired central door surround, banks of windows, brick foundation, built-up tar roof; 1940 two-story east/west stair/bathroom additions. Detached auditorium/cafeteria not in footprint, not modelled.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 90.0 point-in-footprint, dist 0.0 m, area 917.9 m2; margin 79.9 over next candidate. 48.5x24.1 m extent fits school+side additions.
Anchor = footprint ring vertex-mean (-77.94234529375001, 34.22151048125), never the NRHP point
(-77.94235170499996, 34.221509120000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.5x24.1 m form on footprint axes
   (u at -174.1 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.
5. Fix round (stage 5): Massing now tiles the 917.9 m2 footprint polygon (main block, projecting central entrance bay, 1940 east/west side additions set back from the front) instead of the full 48.5x24.1 m rectangle; windows are banks of individual openings, the unsupported arched centre window is a rectangular bank, parapet/cornice/basement bands follow each mass, and the window accent is darkened. Judge stage-3 largest discrepancy addressed; awaiting re-judge.

Heights eave 10.6 m / total 11.6 m. Palette wall [0.58, 0.32, 0.26, 1],
roof [0.28, 0.27, 0.27, 1], accent [0.34, 0.38, 0.44, 1], texture brick.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 98000231 (NC tranche-3, independent judge J5)

Scores: 3.0/3.0/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Full 48.5x24.1 m rectangle (1,169 m2) overfills the 917.9 m2 footprint and erases the 1940 side-addition breaks
footprintProblem: wrong-shape

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

Two-storey brick Classical Revival school, raised basement, terra-cotta-toned cornice, central projecting entrance bay with pilasters/steps, side entrances and large regular windows follow the extract, on a confident point-in-footprint match. But banks of windows become single wide openings in an invented 11-bay rhythm, the arched upper centre window is unsupported, roof is a plain slab with no parapet reading, and the rectangular massing ignores the actual footprint shape/additions. Brick/terra-cotta palette is plausible, accent a little pale.

## Regression / detail check

Windows regular, no overlap, but banked-window detail lost. Silhouette: entrance bay/cornice read; no tower/spire issue. Rectangle overfill is the regression against footprint evidence.

## Re-judge — stage 5 (NC tranche-3, independent re-judge RJ4)

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: All masses share one uniform eave/parapet height and bank counts are invented, with terra-cotta detailing reduced to generic cornice/parapet/basement bands
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Evidence: README substitute NC HPO extract (NPS PDFs not-digitized placeholders, no NPS photos viewed), sculpt.py inspection, candidate.gltf bounds, and a render of candidate.gltf. Stage-5 fixes verified in code: massing tiles the 917.9 m2 footprint polygon (main block, projecting central entrance bay, 1940 east/west additions set back from the front; summed mass area about 914 m2) instead of the full bounding rectangle, windows are banks of individual openings, the unsupported arched centre window is now a rectangular bank, parapet/cornice/basement bands follow each mass, and the window accent is darkened. Central door surround with pilasters/entablature, side entrances, raised basement and brick/tar-roof palette follow the extract; detached auditorium correctly omitted as outside the footprint.

Regression / detail check: No regression versus stage 3 — rectangle overfill and side-addition erasure fixed, banked windows restored as regular individual openings with no overlap, arched invention removed. Silhouette: entrance bay, cornice and parapet read; no tower/spire issue.
