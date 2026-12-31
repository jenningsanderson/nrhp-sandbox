---
nrhp_ref: '88001127'
name: Whalley, William, Homestead
state: rhode-island
county: Bristol
city: Little Compton
address: 33 Burchard Ave.
gers_id: 628011a0-4087-4f6f-bde3-c418260b6a85
overture_version: 2
status: held
lon: -71.16876355555556
lat: 41.54350155555556
eave_height_m: 3.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001127
sculpt: sculpt.py
anchor:
  lon: -71.16876355555556
  lat: 41.54350155555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b5705985cdca51c0d9cf622992c54440020ea14acdca51c0812040868ec54440b00111e2caca51c0a5f622da8ec54440c26c020ccbca51c021b0726891c544405682c5e1ccca51c09ed1562591c544407f2f8507cdca51c00820b58993c54440d82c978dceca51c055bdfc4e93c544404f779e78ceca51c098e0d40792c54440b5705985cdca51c0d9cf622992c54440
  bbox:
  - -71.168857
  - 41.543412
  - -71.168633
  - 41.543565
publishable: false
held_reason: assumptive nearest match score 28.4 dist 11.6m; barn/outbuilding not
  modelled
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: assumptive nearest match score 28.4 dist 11.6m; barn/outbuilding not
    modelled
  sculptor_agent: b3d2a3c5-90a0-4f2b-b2fe-f584a389e6e5
  judge_agent: 4272c76c-41fc-4d5d-9d88-a00f04e8da75
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001127 — Whalley, William, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Match decision

Chosen 628011a0 score28.4 dist11.6m, nearest <=25m ASSUMPTIVE flagged (no road/name evidence in candidate data); plan = main house + rear NW ell/garage as described. Rejected 8b5682bb (48m S, taller) as barn across yard in photo 1; others 132m+. NRIS address 33 vs nomination 55 Burchard Ave. Barn/outbuilding flagged, not modelled. Anchor = footprint ring vertex-mean (-71.16876355555556, 41.54350155555556), never the NRHP point.

## Evidence

Section 7 + Photos pp.1,3: five-bay 1.5-story shingle farmhouse c.1815-1830 faces south, centre chimney/door, 6/6 sash, stone foundation/steps, bulkhead, rear ell + modern garage.

## Model / stages / heights

1 main/ell/garage massing; 2 five-bay south front, door/steps, gable windows, bulkhead; 3 shingle palette, stone base, cornice, parged chimney, skylight (dormer removed after render/photo comparison - photo shows skylight only). Render: massing/chimney/centre door match photo 3; painter sorting hides some south windows in iso view. Eave 3.3m / total 6.4m (see sculpt.py height note).
Gaps/inference: unseen elevations follow documented rhythm; fine ornament is
bands/blocks; no Mapillary used (NPS photos sufficient).

## Judge reviews

# Judge review — 88001127 Whalley, William, Homestead

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos (south/east elevations, rear ell/garage view; cache
extracts 88001127-01/03/05) and `judge-render.png` rendered from
`candidate.gltf` with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3.

Final scores: 4/3.5/3/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: West gable end is blank (documented picture window missing) and the bulkhead is a solid block rather than slanted doors
footprintProblem: none

## Per-category justification

- Massing/roof 4/5: Five-bay 1.5-story main block (12.2 x 8.7 m, eave
  3.3 m, ridge 6.4 m), lower rear ell and attached garage, and central
  chimney match Section 7 ("five bays wide with a central entrance and
  gable roof... early one room gable-roofed ell, lower in height than the
  main house... attached to the rear at the northwest corner, and to this
  ell is attached a relatively modern, single car garage") and the
  south/east photo. Roof skylight on the south slope matches the photo
  (correctly no dormer). Deductions: ell/garage roof junction is clunky in
  the render and the chimney (1.15 m square to 7.6 m) reads slightly
  oversized, though a massive central chimney is documented.
- Openings/bays 3.5/5: South front is exactly right — four 6/6-type sash
  windows symmetric about the centre door (u -0.6,1.6, door 3.9, 6.2,8.4) —
  and the east gable has two windows plus attic window as photographed.
  Bay rhythm is regular, no regression. Deductions: west gable end has no
  openings, missing the documented single-plate picture window ("a
  single-plate glass 'picture' window... on the west end of the house");
  rear/ell openings are sparse versus the rear photo (main rear door and
  paired windows, ell door/window); garage door is placed on the north
  wall (v 7) whereas the rear photo shows garage doors facing the
  driveway approach — placement is at best unverified.
- Features 3/5: Stone steps, door cornice block, cornice band, skylight
  and parged chimney cap are present. Deductions: bulkhead at the west end
  of the south facade is a solid dark box, not the documented "bulkhead
  with slanting wood doors"; door pilasters/fluted surround are reduced to
  a single trim block; rake boards/corner boards not distinguished.
- Materials/color 3.5/5: Weathered brown-grey shingle walls, dark shingle
  roof, cream trim and light parged chimney match the photos in value.
  Deductions: wall texture is `clapboard` (horizontal lines) rather than
  wood shingle; foundation band uses near-black accent instead of
  fieldstone/granite; trim is cream rather than the white-painted trim in
  the photos.
- Footprint fit 4.5/5: Model rectangles tile the Overture footprint
  almost exactly in the sculpt UV frame (footprint u -7.2..10.1,
  v -9.7..7.0; main house u -2.2..10, v -9.7..-1; ell/garage block
  u -7.2..0.6, v -1..7 with the correct notch). Half point withheld only
  because the ell/garage split within the north block is inferred.

## Identity assessment

Assumptive match, explicitly flagged, and the flag must stay: chosen
footprint is nearest at 11.6 m with score 28.4 and no road/name evidence
in candidate data; NRIS address (33 Burchard Ave.) differs from the
nomination (55 Burchard Ave.). That said, identity is well supported by
plan convergence — main house plus rear NW ell/garage exactly as described,
with the taller candidate 48 m south correctly rejected as the barn across
the yard in photo 1. Barn, outbuilding and well are flagged and not
modelled; this is a main-house model of a farm complex, not a
wrong-footprint model. No partial-complex concern for the house itself.

## Regression/detail check

Window regularity and five-bay rhythm preserved exactly; no complexity
added without evidence. Silhouette details correct: centre chimney, no
dormer (skylight only, as photographed), no invented ornament/signage.
Detail gaps are omissions (picture window, slanted bulkhead), not
regressions.

## Concrete fix instructions (fix round, optional polish — already passing)

1. Add the west-end picture window and a west gable attic window if
   evidenced; verify garage door orientation against the rear photo and
   move it to the driveway-facing wall if needed.
2. Replace the solid bulkhead box with slanted bulkhead doors at the west
   end of the south facade.
3. Recolor foundation band to fieldstone grey; whiten trim; switch wall
   texture from clapboard lines to a shingle pattern if available.
4. Add rear-elevation door/paired windows and ell door/window per the rear
   photo; add simple door pilasters.
