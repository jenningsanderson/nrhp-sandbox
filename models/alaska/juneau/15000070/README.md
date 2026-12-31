---
nrhp_ref: '15000070'
name: Rudy-Kodzoff House
state: alaska
county: Juneau
city: Juneau
address: 2865 Mendenhall Loop Rd, C-0
gers_id: 07a316e4-f771-4c71-9b15-ed735011e539
status: finished
held_reason: null
lon: -134.5817776375
lat: 58.3748039
eave_height_m: 3.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000070
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.5817776375
  lat: 58.3748039
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000086a9d2bb9dd260c080f10c1afa2f4d409dff0d909ed260c0a9e04b3cfb2f4d407f2b7ef89ed260c01b88c0ecf92f4d4082250d249ed260c05dd9aac9f82f4d4062fe65529ed260c0e0a35934f82f4d40151f9f909dd260c02828452bf72f4d404ea2b9a99cd260c01bb6d210fa2f4d4065e1eb6b9dd260c068f1bd1afb2f4d4086a9d2bb9dd260c080f10c1afa2f4d40
  bbox:
  - -134.5819056
  - 58.3747305
  - -134.5816239
  - 58.3748546
publishable: true
---

# 15000070 - Rudy-Kodzoff House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed — not digitized, text-only)

- "1-1/2 story, rectangular, Craftsman style bungalow... front-gabled roof with triangular knee braces and a shed-roofed dormer"
- "house measures 28 by 32 feet. There is a 36-9 by 16-7 covered front porch... wraps around the front and a portion of the south facade"
- "concrete covered porch supported by concrete piers topped with Doric columns"
- Photos PDF: not digitized placeholder — text-only evidence, labelled as such.

## Match decision

Chosen 07a316e4 nearest at 1.6m (score 38.4, margin 21 over next), 113m2 vs documented house+porch; footprintProblem=none.
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main block on raised basement, steep front gable, wrap porch decks/roofs.
2. Openings: front door/windows/gable window, side/back windows, south shed dormer.
3. Materials/refinement: Doric columns on piers, porch rails/steps, knee braces, chimney, foundation.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Cream stucco, dark standing-seam roof, wood-shingle dormer (accent). Eave 3.7m, ridge 7.3m.

## Gaps

- No nomination photos digitized; elevations from text only.
- Porch dimensions in text exceed footprint; porch fitted inside footprint.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.5 / 3.0 / 3.5 / 3.5 / 3.5, mean 3.40, HELD, footprintProblem `none`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): documented 28x32 ft house + wrap porch refitted inside the footprint ring (porch previously spilled south of it); documented opening counts - front pair+single+gable pair, south 3 + kitchen door, north 4, rear pair+single+gable pair - with geometric (diamond) upper sash; shed-roofed dormer rebuilt as a single-slope shed with wood-shingle body and window pair; triangular knee braces + exposed rafter tails legible; porch roofs lightened; openings proud, panelized walls, wall baseColorFactor. Text-only evidence (Photos not digitized).

Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.6 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/3.5), footprintProblem `none`.
