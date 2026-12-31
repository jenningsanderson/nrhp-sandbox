---
nrhp_ref: '89000130'
name: US Post Office--Buhl Main
state: idaho
county: twin-falls
city: Buhl
address: 830 Main
gers_id: 7bdbe93c-1175-48e9-9577-466261b6ad58
overture_version: 4
status: finished
held_reason: null
lon: -114.75877
lat: 42.600032999999996
eave_height_m: 5.6
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000130
sculpt: sculpt.py
anchor:
  lon: -114.75877
  lat: 42.600032999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bbb6b75b92b05cc0374f75c8cd4c454087c3d2c08fb05cc0feb8fdf2c94c454011e15f048db05cc01a36cafacd4c454045d4449f8fb05cc053cc41d0d14c4540bbb6b75b92b05cc0374f75c8cd4c4540
  bbox:
  - -114.758933
  - 42.599913
  - -114.758607
  - 42.600153
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000130 — US Post Office--Buhl Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1940 one-story buff-brick post office on raised basement, SE front five flat-arched bays (centre recessed double-door entry, two tall window bays each side), granite steps flanked by square buttresses with bronze lanterns, sandstone frieze/cornice, hipped copper roof over front portion topped by square copper-and-glass cupola, flat tar roof rear, NE/SW sides four window bays (SW one bricked-in with small lights), rear loading platform. Photos front + both corners.

## Match decision

score 39.3 (>=34), dist 0.7m, area 354m2; square 19.4x18.4m outline matches photo massing.
Candidate 7bdbe93c-1175-48e9-9577-466261b6ad58 v4 score 39.3, dist 0.7m, area 354.1m2, height 5.449643611907959, evidence ['dist 0.7m']; score>=34.
Anchor = footprint ring vertex-mean (-114.75877, 42.600032999999996), never the NRHP point [-114.75878326699996, 42.59991088400005].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 44.8deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 5.6 m / total 10.3 m from nomination stories/dimensions and photo proportion.
Wall [0.72, 0.58, 0.38, 1], roof [0.3, 0.42, 0.38, 1], accent dark glass, texture brick — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Eagle grille/mural lettering not modelled; rear platform simplified. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Tall glazed cupola seated on the front hip ridge with copper cap; hip confined to the front portion and rear roof flat dark tar inside a brick parapet; plain tall sash and recessed double door with two-panel transom (no grids); deepened sandstone frieze/cornice and distinguished raised basement; rear loading platform kept, floating canopy removed so nothing crosses rear windows; buff brick paler/less orange.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: cupola rebuilt tall/slender/glazed (1.5m square, glazed 7.5-10.0m, copper cap to 10.75m) per photos; front/side sash narrowed to tall 1.15-1.2m; wall texture carries buff brick with white baseColorFactor (no double-darkening), plain sash accent [0.10,0.14,0.18].

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 89000130 — US Post Office--Buhl Main — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/3.0/3.0/3.5/4.0 = 3.3
Verdict: HELD
Largest discrepancy: Cupola is sunken into the hipped roof and the rear loading canopy floats across the rear windows.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Front five flat-arched bays, centre entry, steps/buttresses/lanterns, four side bays and the bricked SW bay are present and the square footprint fits. But the hipped copper roof reads over most of the depth with the flat tar rear as a slab behind it, the square copper-and-glass cupola barely clears the ridge from the front (photos show a tall cupola), front sash/door are invented 2x3 grids rather than tall sash with transom, the sandstone frieze/cornice is a thin line, raised basement is not distinguished, and the rear platform roof is an unsupported green bar cutting the rear windows. Buff brick is too orange; copper green is right.

## Fix instructions (next round)

- Raise/resize cupola to photo proportion, seated on the hip ridge with glazed sides and copper cap.
- Confine hip to front portion; make rear roof clearly flat tar at eave level.
- Replace grid sash/door with plain tall sash, recessed double door and two-panel transom; deepen frieze/cornice.
- Support or remove rear canopy; do not let it cross window openings. Tone buff brick paler.

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Cupola remains short and squat against the tall slender glazed cupola in photos, and front sash are too wide for the tall narrow bays.
footprintProblem: none
Final scores: 3.5/3.5/3/3.5/4 = 3.5
Verdict: PASS
Largest discrepancy: Cupola glazing is a coarse 2x3 grid and the flat rear tar roof reads as an oversized black slab, with frieze/cornice and lanterns weak against photos.
footprintProblem: none
