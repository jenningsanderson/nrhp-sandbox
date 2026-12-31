---
nrhp_ref: '77001571'
name: Cordova Post Office and Courthouse
state: alaska
county: Valdez-Cordova
city: Cordova
address: 2nd St.
gers_id: f67f8e0e-3fe6-4a1e-ac1b-bbe06aabbc9a
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -145.7574933
lat: 60.5443464
eave_height_m: 10.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001571
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.7574933
  lat: 60.5443464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000026b7dc4f3c3862c010d6b5acb1454e40aa10ea7d3e3862c0d51929a5b1454e40f5e450753e3862c0f1db6b9ca8454e40708b43473c3862c02d98f8a3a8454e4026b7dc4f3c3862c010d6b5acb1454e40
  bbox:
  - -145.7576284
  - 60.5442081
  - -145.7573582
  - 60.5444847
publishable: false
---

# 77001571 - Cordova Post Office and Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/2.5), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'L-shaped, 49 feet across front and 84 feet deep... low hip roof, squared brick chimneys'; front three stories
- 'double leaf entry doors... 12-light and 24-light double hung sashes, classical balance'; concrete construction
- Photo: pale three-story block, low hip roof, regular tall windows, entry canopy

## Match decision

448m2 at 17.5m, now Cordova Telephone Cooperative: same building reused; size/position convergence
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: three-story concrete block, low hip roof.
2. Openings: six-bay fronts three floors, offset double entry with canopy.
3. Materials: pale concrete, dark roof, brick chimneys, cornice.

5. Judge fix (stage 5): rebuilt as documented L plan (49 ft front x 84 ft deep) within/against footprint: three-storey street front bar + rear leg, low hip roofs, documented front fenestration (double-leaf entry + canopy at left, four small ground sashes, 12-light over entry, three 24-light centre sashes, 18-light end sash, matching third tier), cornice band, sparse evidence-based side windows and L-tip service door; wrong-shape footprint flag kept. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.84, 0.82, 0.78, 1], roof [0.4, 0.39, 0.38, 1], accent [0.17, 0.19, 0.21, 1], texture concrete. Eave 10.2m, total 12.0m.

## Gaps

- L-plan simplified to rectangular footprint; current name differs (telephone cooperative)

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.80. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/2.5), footprintProblem `wrong-shape`.
