---
nrhp_ref: '100003385'
name: Kulis Hangar 1, Building 3
state: alaska
county: Anchorage
city: Anchorage
address: 5005 Raspberry Rd.
gers_id: 400a7c2d-04b0-49d6-9b42-e7d00480ed4b
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.97253576315788
lat: 61.16544170526316
eave_height_m: 11.8
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003385
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.97253576315788
  lat: 61.16544170526316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000598baaba22bf62c0d943561234954e40170caeb923bf62c0c806770c34954e408c48b9a023bf62c0c438c9a024954e409f1edb3220bf62c0b82eebb424954e40d2b0732e20bf62c0830df4f521954e405e32e94a1fbf62c0008bfcfa21954e40e4c2dc491fbf62c054d10e6e21954e402c4a647a1dbf62c0e38bf67821954e40a9c76c7f1dbf62c0643090b124954e403a8b28371bbf62c01d6a25be24954e40b61f3a4e1bbf62c07adff8da33954e40fb7b84f51abf62c0391e7ddd33954e4075eb90f61abf62c03e09c78734954e40f2dbc6551bbf62c0158a198634954e406c4bd3561bbf62c0cd7bf72235954e40a05225ca1ebf62c0d985d50e35954e40b612ba4b22bf62c0e58fb3fa34954e402153e34a22bf62c0980c118134954e40099b4bbb22bf62c0d9cd8c7e34954e40598baaba22bf62c0d943561234954e40
  bbox:
  - -149.973111
  - 61.1650827
  - -149.9720409
  - 61.1656841
publishable: false
---

# 100003385 - Kulis Hangar 1, Building 3

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7 read; Photos PDF is a placeholder, form from Section 7)

- 1959 hangar 176x157ft, 48ft tall, 3.5-story, slightly gabled membrane roof, gal-bestos cladding, huge folding doors on north
- 1963 two-story west lean-to full depth with grouped 1/1 windows
- Photos placeholder; form from Section 7 description

## Match decision

point-in candidate 3240m2/67.2x57.4m vs documented hangar 176x157ft plus 1963 west lean-to: footprint too-big, documented hangar modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented hangar + west lean-to inside footprint.
2. Openings: huge north folding doors, lean-to grouped windows.
3. Materials: gray gal-bestos cladding, membrane gable roof.

## Palette / heights

Wall [0.62, 0.64, 0.63, 1], roof [0.5, 0.52, 0.52, 1], accent [0.2, 0.24, 0.28, 1], texture siding. Eave 11.8m, total 14.6m.

## Gaps

- Footprint too-big; folding-door leaves as four dark panels; membrane roof as shallow gable

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.00 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.0/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Roof flattened to a slightly gabled membrane profile (ridge 14.6 to 12.95 m); folding-door leaf seams, horizontal joints and head track at full height; grouped lean-to windows both floors on the west face; galbestos panel seams on the long side wall.

Unaddressed / still open: Photos placeholder — text-only; footprint too-big (3240 m2, deeper than hangar+lean-to) unchanged.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.5), footprintProblem `too-big`.
