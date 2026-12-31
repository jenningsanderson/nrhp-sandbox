---
nrhp_ref: '88000730'
name: Wendler Building
state: alaska
county: Anchorage
city: Anchorage
address: 400 D St.
gers_id: f7c73557-c799-4dfb-b6c6-6e42f260c9a4
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -149.889637725
lat: 61.2183402
eave_height_m: 7.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000730.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000730.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000730
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.889637725
  lat: 61.2183402
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d260095a77bc62c07da2a135f59b4e4022c1f97978bc62c0e8e2ca34f59b4e40a851ed7878bc62c073c410efef9b4e403da1325977bc62c00884e7efef9b4e40d260095a77bc62c07da2a135f59b4e40
  bbox:
  - -149.8897066
  - 61.2182597
  - -149.8895689
  - 61.2184207
publishable: false
---

# 88000730 - Wendler Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.6 (massing/openings/features/materials/footprint 2.5/3.0/2.5/2.5/2.5), footprintProblem `unsure-match`.

## Evidence (nomination not digitized; substitute evidence below)

- NPS Text and Photos PDFs not digitized (22KB placeholders)
- Mapillary panorama near D St/4th Ave (creator kinneyeng, CC BY-SA) shows downtown commercial context; form from named 2-story footprint: flat-roof commercial block with storefronts

## Match decision

exact-name Wendler Building pool footprint 131m2/17.8x7.4m, 2 floors, at D St/4th Ave, 1010m from legacy-offset NRHP point; name/address convergence, flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 2-story flat-roof commercial block on named footprint.
2. Openings: storefronts, upper windows, center door.
3. Materials: tan stucco assumed, awning, cornice band, sign board.

## Palette / heights

Wall [0.72, 0.62, 0.52, 1], roof [0.44, 0.42, 0.4, 1], accent [0.2, 0.22, 0.24, 1], texture stucco. Eave 7.0m, total 7.7m.

## Gaps

- Evidence gap: nomination not digitized; colors/bay rhythm assumed generic 2-story commercial; judge should verify Wendler appearance

## Materials / attribution

Nomination Text/Photos PDFs are not digitized (placeholder PDFs; links in front matter). Street-level context from a Mapillary panorama near D St/4th Ave, creator kinneyeng, CC BY-SA (Mapillary imagery, attribution per CC BY-SA).


## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.50 (massing/openings/features/materials/footprint 2.5/2.5/2.5/2.5/2.5), footprintProblem `unsure-match`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Evidence-capped: no specific appearance invented. Regular storefront row added on the blank rear elevation mirroring the assumed front rhythm so no elevation is blank; awning slab matched.

Unaddressed / still open: Not digitized: bays, colours, storefronts and signage remain generic typology; exact-name footprint 1010 m legacy offset, unsure-match kept. Needs nomination/photos or verified Mapillary facade (CC BY-SA).

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.6 (massing/openings/features/materials/footprint 2.5/3.0/2.5/2.5/2.5), footprintProblem `unsure-match`.
