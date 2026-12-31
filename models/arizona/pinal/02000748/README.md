---
nrhp_ref: 02000748
name: S.S. Blinky Jr. Building
state: arizona
county: pinal
city: Casa Grande
address: 511 W. Second St.
gers_id: 049e320f-4910-4160-837e-d9c99e187f4e
overture_version: 4
status: held
held_reason: 'identity_held: assumptive nearest <=25m, ship form converges'
lon: -111.75884207
lat: 32.87962625
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000748
sculpt: sculpt.py
anchor:
  lon: -111.75884207
  lat: 32.87962625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000d2c43bc093f05bc07d44a74297704040678412c193f05bc0833529609670404086ee48ab90f05bc0b3b9c557967040402d8fda6990f05bc0e8b2e26597704040d5a8d1f58ef05bc09572086696704040db0f1da78df05bc04274ad6296704040e1fd028b8df05bc078fd3850967040407c0a80f18cf05bc04e7e8b4e96704040becbfbee8cf05bc00b2769fe987040400ecc1b7192f05bc08c834bc79c7040400e25a47f93f05bc0caada47098704040c056ae5c94f05bc088ec2873987040401f76f05d94f05bc0a7c3544497704040d2c43bc093f05bc07d44a74297704040
  bbox:
  - -111.7590556
  - 32.879587
  - -111.7586019
  - 32.8797845
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: assumptive nearest <=25m, ship form converges'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000748 — S.S. Blinky Jr. Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

S.S. Blinky Jr. Building: Streamline Moderne auto showroom, concrete block smooth white stucco, ship imagery with curving bow at east end, round windows, large horizontal band of steel-framed display windows, flat roof, stainless railings, two stories (upper central block), anchor/name on bow (lettering not modelled). Photo: long white showroom, raised central block, canopy left, bow right.

## Match decision

Chosen GERS `049e320f-4910-4160-837e-d9c99e187f4e` v4, score 20.9, dist 19.1 m,
area 572.5 m², sources Microsoft ML Buildings.
score 20.9, dist 19.1m, area 572.5m2, 42m long ship-form polygon with tapered bow; nearest by 13.2 margin. Exact polygon prism + bow cylinder.
Next candidate: fba47e0a-b1d2-45a4-adc1-882c9a8b6de6 score 7.7 dist 32.3 m area 79.4 m².
Identity: identity_held: assumptive nearest <=25m, ship form converges.
Anchor = footprint ring vertex-mean (-111.75884207, 32.87962625), never the NRHP point [-111.75924583599999, 32.87971356300005].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -22.1°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Set upper central block back from front facade creating documented roof terrace/deck (slab, stepped-down parapets, stainless pipe railings, two deck doors); moved five round portholes to first floor in 2+3 groupings with false niche, display band curving round bow, entry/freight/garage doors added, anchor on bow, aerial on deck (total 8.6 m); removed invented sign band. Regression: ship/bow silhouette retained, lettering still not modelled.

Palette WALL [0.94, 0.92, 0.88] texture stucco, ROOF [0.35, 0.36, 0.38], ACCENT [0.12, 0.22, 0.26]
— chosen to read as the documented material, not generic tan.
Heights eave 4.8 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000748 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3.5/2.5/2.5/4/3.5 = 3.20
Verdict: HELD
Largest discrepancy: upper central block is flush with the front facade, eliminating the documented roof terrace/deck around it; five round first-floor porthole windows are instead placed on the upper block
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Streamline Moderne S.S. Blinky Jr.: long ship form with curving bow, smooth white stucco, horizontal steel display-window band curving round bow, round windows in 2+3 groupings plus false niche, small centred second storey with deck, parapets curving to pipe railing, entry/freight/garage doors, anchor and name on bow. Model has long polygon, bow cylinder, central block, display band, railing strip and white stucco palette, but display band is straight, doors/freight/garage/anchor missing, sign band is invented on upper block (lettering not modelled), and deck does not exist geometrically. Footprint ship form converges though assumptive at 19.1 m.

## Regression / detail check
Regression/detail: sign band adds undocumented complexity; round windows regular but misplaced. Silhouette bow/central block present, crow's-nest/anchor/aerial absent.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: large steel display-window band curving round the bow is still weak; upper block is chunky and aerial is unevidenced
footprintProblem: none

### Critique
Streamline ship form now works: curving bow, upper central block set back creating roof terrace/deck with stepped parapets, stainless pipe railings and two deck doors, five first-floor portholes in 2+3 groupings plus false niche, entry/freight/garage doors and anchor. Smooth white stucco palette correct; display band and lettering (correctly not modelled as text) remain the weak reading.

### Regression / detail check
Regression vs stage-3: portholes moved to documented floor, invented sign band removed, terrace is documented; small aerial is unevidenced complexity but minor. Detail check: bow/anchor/porthole silhouette legible, no spire/signage confusion.
