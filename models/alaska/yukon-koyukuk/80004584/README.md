---
nrhp_ref: '80004584'
name: Presentation of Our Lord Chapel
state: alaska
county: Yukon-Koyukuk
city: Nikolai
address: In Nikolai
gers_id: 69ae8fef-a531-4da2-9280-eed77a951af5
status: finished
held_reason: null
lon: -154.376352175
lat: 63.01261315
eave_height_m: 3.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004584
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -154.376352175
  lat: 63.01261315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089e9e7f20b4c63c0553607639f814f4088a130830c4c63c009e7ae809d814f4057186c340a4c63c08d89833a9b814f403d1059a4094c63c0d9d8db1c9d814f4089e9e7f20b4c63c0553607639f814f40
  bbox:
  - -154.3765274
  - 63.0125497
  - -154.376177
  - 63.0126766
publishable: true
---

# 80004584 - Presentation of Our Lord Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- Segments vestibule/nave/altar lengths 11\'10"/23\'10"/11\'9", widths 16\'3"/18\'1"/16\'6" (Russian Orthodox multi-property nomination, Nikolai section Item 7 p.26)
- Nave four-sided pyramidal roof + octagonal cylinder + onion crown + Russian Orthodox cross; end segments medium gable roofs with RO crosses; entrance on south wall of vestibule

## Match decision

point-in-footprint 118.3m2/16.2x7.3m; documented three segments (vestibule/nave/altar) total ~14.6m long, widths 4.9-5.5m, fits footprint
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: vestibule/nave/altar segments, pyramidal nave roof.
2. Openings: nave windows, south vestibule door.
3. Materials: light siding, octagonal drum + onion crown, three RO crosses.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.86, 0.84, 0.78, 1], roof [0.4, 0.44, 0.42, 1], accent [0.2, 0.24, 0.26, 1], texture clapboard. Eave 3.8m, total 9.6m.

## Gaps

- Onion crown approximated octagonal cone; segment orientation along footprint axis provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Enlarged octagonal drum and bulbous onion crown with RO cross; side onion finials on poles per photo; two large nave windows per side; segment roof overhangs trimmed for cleaner intersections.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/4.0), footprintProblem `none`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3/3/3.5/4 = 3.40, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/4.0), footprintProblem `none`.
