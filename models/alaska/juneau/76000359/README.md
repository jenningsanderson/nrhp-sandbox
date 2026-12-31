---
nrhp_ref: '76000359'
name: Alaska Governor's Mansion
state: alaska
county: Juneau
city: Juneau
address: 716 Calhoun St.
gers_id: fc23e489-6395-485e-bf58-8ece8f3b5fba
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -134.4166129
lat: 58.302329375
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000359
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.4166129
  lat: 58.302329375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de41470654cd60c0cd36dcecb4264d408335296056cd60c027ca94c5b3264d402195bd0056cd60c0cf76966ab0264d403b3f202b53cd60c0bd056dcdb1264d40de41470654cd60c0cd36dcecb4264d40
  bbox:
  - -134.4167939
  - 58.3022588
  - -134.4164024
  - 58.3023964
publishable: false
---

# 76000359 - Alaska Governor's Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.5), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- "two-and-a-half story frame structure, built over a full sized cellar on concrete walls. The general dimensions are approximately 58 by 60 feet"
- "southern exposure is equipped with a broad terrace extending the full length of the building, covered in the centre to a height of two stories by a pillared porch or balcony"
- "entrance is on the northeast side and is covered with a smaller pillared porch"

## Match decision

Chosen fc23e489 point-in-footprint score 90; 221m2/21.8x13.1m vs documented 58x60ft (~323m2), footprintProblem=wrong-shape. Named "Alaska Governors House" footprint 85m away rejected (point-in wins; likely duplicate/misplaced OSM name).
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main block, hip roof, south terrace + 2-story porch, NE entry porch.
2. Openings: regular sash rows, centre French doors, NE door, six dormers.
3. Materials/refinement: porch pillars, balcony rail, steps, cellar/cornice bands, chimneys.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

White frame siding, dark hip roof. Eave 7.6m, ridge 10.8m.

## Gaps

- Footprint wrong-shape (narrower than documented); dormer count inferred.
- Nomination photo p.1 appears to show an earlier residence; form taken from Section 7 text.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.0 / 3.0 / 3.0 / 3.5 / 2.5, mean 3.00, HELD, footprintProblem `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): documented approx. 58x60 ft near-square plan fitted inside the elongated footprint (main block 13.0x10.0 m + full-length south terrace) instead of stretching to the ring; two-storey colonnade at commanding scale - four pillars paired two-and-two at the outside corners (Section 7), r=0.30, capitals, balcony + terrace rails, central-third width; three documented south-east peaked dormers + central flagstaff (inferred north dormers dropped); NE porch inside the ring; openings proud, panelized walls, wall baseColorFactor.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.5), footprintProblem `wrong-shape`.
