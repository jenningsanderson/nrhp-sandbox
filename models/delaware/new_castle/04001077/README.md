---
nrhp_ref: '04001077'
name: Holladay--Harrington House
state: delaware
county: new_castle
city: Greenville
address: 3705 Kennett Pike
gers_id: cff35528-a788-43a3-aec1-9311da4999b9
overture_version: 2
status: finished
lon: -75.59272316111111
lat: 39.774550572222225
eave_height_m: 7.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001077
anchor:
  lon: -75.59272316111111
  lat: 39.774550572222225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000a376bf0af0e552c02de34b4d27e3434008399446f1e552c00adf56d526e343405bdbca01f1e552c0f9d5c16625e34340148b29a2f0e552c06a49ec7f25e3434073ad07ddefe552c048f542a621e34340de776748f0e552c0908d9b7521e3434020f4c70ff0e552c08aea083b20e343403eb4eaceeee552c0a8e90ebd20e34340ebfaaa01efe552c024d7a8e221e343403f19e3c3ece552c0536fb2b222e34340aae3422fede552c05e2ba1bb24e34340b6018ef3ede552c0ed5b525a24e34340b013a80feee552c07cce82f524e34340f233e48eede552c04673092c25e34340ebb82b05eee552c0b0ef79b427e3434056c50a6defe552c0c274102a27e343406ef0cf56efe552c0fe4a427d26e3434085eae6e2efe552c0642a583e26e34340a376bf0af0e552c02de34b4d27e34340
  bbox:
  - -75.5928513
  - 39.7744211
  - -75.592576
  - 39.7746492
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001077 — Holladay--Harrington House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 2.5-storey stucco, tile hip, 3-bay west facade French doors/oriel, single-storey sun porches NW/SW, library NE + kitchen wing rear, 3 end chimneys. West-facade photos viewed.

Identity confidence: high (exact name + plan convergence). Chosen GERS cff35528-a788-43a3-aec1-9311da4999b9 v2,
score 49.9, dist 15.1 m, area 314.6 m2,
Overture height 7.098694801330566, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Holladay-Harrington House",
evidence ['dist 15.1m', "name-sim 1.00 'Holladay-Harrington House'"]. NRHP point [-75.59240326199995, 39.77451492600005] (never the anchor).
Match decision: Top exact-name candidate kept (49.9, 15.1 m, 314.6 m2); outline reads sun porches + rear wings. Unnamed 620 m2 at point rejected oversize/merged.
Anchor = footprint ring vertex-mean (-75.59272316111111, 39.774550572222225), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/parapets/chimneys/porches as documented; lettering not modelled.

Heights: eave 7.3 m, total 10.4 m. 2.5 storeys: main eave 7.3 m, terra-cotta tile hip ridge 10.4 m, sun porches 3.5 m parapet, library/kitchen wings 2 storeys (Sec.7 + Photos); Overture height 7.10 m agrees with eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round)
Judge HELD (3.4): sun porches read as detached pavilions extending
facade width. Evidence re-check: west-facade photos and the footprint
outline (porch east edge u=-1.7) show full-depth pavilions flanking the
main block and projecting forward of the facade line at NW/SW corners;
the defect was their modelled 2.4 m thin-strip depth. Fix: porches
deepened to u -8.6..-1.7, attached along main-block end walls, with
glazed end/east-return faces and terrace doors, parapet bands to match;
south/north elevations changed from invented regular 5x2 sash to
documented irregular fenestration (south ~5 bays incl. kitchen wing,
north two/three 8/8 sash above porch). Regression check: main block,
hip roofs, oriel, chimneys, west 3-bay rhythm unchanged.
candidate.gltf rebuilt no-args, copied byte-identical to
rounds/stage-5.gltf; render checked vs west-facade photos.

## Judge reviews

# Judge — 04001077 (New Castle tranche NJ1, independent judge, did not sculpt)

Final scores: 3/3.5/3.5/4/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Single-storey sun porches extend well beyond the main block's north/south ends and read as detached pavilions, rather than projecting forward at the NW/SW corners flush with the end walls.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC1) and candidate.gltf render in judge-scratch-NJ1/04001077.png. Note: flat renderer shows textured walls as tan and painter-sort artifacts on large roof triangles; materials judged from sculpt.py palette/texture, geometry from render + code.

Justification: Massing: 2.5-storey stucco main block, tile hip roof, rear library/kitchen wings and glass vestibule are present, but sun porches overlap the main block by only ~1.2 m in plan and extend the facade width at both ends (render), contradicting Sec.7 corner placement and west-facade photos. Openings: west 3-bay rhythm with central door, narrow lights, French doors under arches, oriel above entrance and five-window sun porches; north/south elevations use invented regular 5x2 sash instead of documented irregular fenestration. Features: oriel, three end chimneys, eave entablature and porch parapets present. Materials: cream stucco and terra-cotta tile roof match well. Footprint: exact-name complex outline and overall extent fit, but porch/main-block split within it is misplaced.

Identity confidence: high — exact Overture name and plan convergence (sun porches + rear wings in outline); oversize unnamed candidate rightly rejected.

## Re-judge — stage 5 (NR9, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/4/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Sun-porch glazing does not match Sec.7 (five windows east and west, four on the end wall): model has five west, three on the north end, a blank south outer end with glazing on its inner face, and only a terrace door on the east return.
footprintProblem: none

Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate (= stage-5, byte-identical) rendered to judge-scratch-NR9/04001077.png and compared with cache-NC1 Text/Photos sheet and prior JUDGE.md. Stage-5 fix verified: porches are now full-depth pavilions flanking the main block and projecting forward of the west facade, as in the west-facade photos and Sec.7 "pavilion-like side sun porches... project forward... at the northwest and southwest corners", no longer thin detached strips; north/south fenestration is now irregular/documented rather than invented regular 5x2 sash. Regression check: main 2.5-storey block, tile hip roofs, west 3-bay French-door/oriel rhythm, rear library/kitchen wings, glass vestibule and three end chimneys unchanged; remaining defects are porch-glazing counts/south-end blankness above, slight porch asymmetry and flat terra-cotta porch roof slabs. Materials judged from palette/baseColor, not flat-render tan wall: WALL cream [0.86,0.80,0.70] stucco texture, roof terra-cotta [0.55,0.32,0.24], trim [0.88,0.83,0.72], accent dark green [0.18,0.24,0.20] — good match. Footprint: exact-name outline, porch/main/rear-wing split now consistent with it.
Identity confidence: high — exact Overture name "Holladay-Harrington House", plan convergence.
