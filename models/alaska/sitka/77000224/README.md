---
nrhp_ref: '77000224'
name: Emmons House
state: alaska
county: Sitka
city: Sitka
address: 601 Lincoln St.
gers_id: 95be99f4-af0b-4b02-822f-ccf64cc851eb
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.32988191666666
lat: 57.05160436666667
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000224
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.32988191666666
  lat: 57.05160436666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e7a331ff8dea60c0b54478c59d864c409cb289828fea60c0d3d3ec269d864c404f46f01a8fea60c059688c7b98864c40979cc9ed8dea60c0d06adcf698864c40db9953138eea60c0f81164a99a864c40c3e457bd8dea60c063809fcc9a864c40e7a331ff8dea60c0b54478c59d864c40
  bbox:
  - -135.3300183
  - 57.0515284
  - -135.3298022
  - 57.0516898
publishable: false
---

# 77000224 - Emmons House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Text PDF image-only (no OCR text layer); Photos p.1 viewed
- Photo: two-story white-sided house, low hip roof, dark rectangular windows, lower entry wing at right, raised foundation

## Match decision

named Emmons House 11.3m 169m2 chosen over 20m2 shed at 8.1m; Text PDF has no extractable text, photo-led
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story main block + one-story entry wing, low hip roof.
2. Openings: regular dark windows both floors, wing entry.
3. Materials: white siding, dark roof/foundation band, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.86, 0.85, 0.82, 1], roof [0.34, 0.33, 0.32, 1], accent [0.15, 0.17, 0.19, 1], texture siding. Eave 6.2m, total 8.6m.

## Gaps

- Section 7 not readable (image-only PDF, no OCR); details photo-only

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 3.0 / 3.0 / 3.5 / 2.0, mean 2.80, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): remodelled as documented near-square 25x25 ft cube centred in outline with low pyramidal hip roof, corner entrance vestibule, larger/fewer picture windows, raised foundation; proud openings, panelized walls, wall baseColorFactor; too-big kept, anchor unverified.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/2.0), footprintProblem `too-big`.
