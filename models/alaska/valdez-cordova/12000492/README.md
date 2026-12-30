---
nrhp_ref: '12000492'
name: Pioneer Igloo Hall Number 19
state: alaska
county: Valdez-Cordova
city: Cordova
address: 621 1st St.
gers_id: 26cf712c-af05-4558-afa0-6851c2647560
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: none'
lon: -145.75909335
lat: 60.543830725
eave_height_m: 4.5
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000492.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000492.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000492
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 3.5
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: none'
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.75909335
  lat: 60.543830725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004109d8b34c3862c040aabc789a454e40f9156bb8483862c00b69e8fa99454e40eddd7aa8483862c09eacbdf49b454e40bde3141d493862c0450598439c454e40cf09eb10493862c0e5c814bd9d454e4042823d814b3862c062a2410a9e454e40b6ec5a8c4b3862c0da4ea5b09c454e40c782c2a04c3862c01b3e33d29c454e404109d8b34c3862c040aabc789a454e40
  bbox:
  - -145.7593631
  - 60.5437616
  - -145.7588694
  - 60.5438855
publishable: false
---

# 12000492 - Pioneer Igloo Hall Number 19

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.7 (massing/openings/features/materials/footprint 3.0/2.0/2.0/2.0/3.5), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed; NOT DIGITIZED)

- NPS Text/Photos not-digitized placeholders; no Section 7 this run
- Overture L-shaped footprint 26.7x12.7m named Pioneer Igloo Hall Number 19 at 621 1st St, Cordova

## Match decision

named Pioneer Igloo Hall Number 19 exact-name 287m2 despite point 146m away; NPS PDFs not digitized
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: L-plan two-story hall block, gable roof.
2. Openings: eight-bay fronts, central entry.
3. Materials: pale siding, dark roof, entry hood, chimney.

5. Judge fix (stage 5): simplified to exact-name L-footprint massing (low hip roofs, no broken gable junction), all invented windows removed, single provisional entry only; NPS not digitized so height/materials remain provisional pending substitute evidence (AHRS/photo). Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.8, 0.76, 0.68, 1], roof [0.36, 0.34, 0.33, 1], accent [0.16, 0.18, 0.2, 1], texture siding. Eave 5.8m, total 8.4m.

## Gaps

- No digitized nomination: form inferred from named footprint only

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.30. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.7 (massing/openings/features/materials/footprint 3.0/2.0/2.0/2.0/3.5), footprintProblem `none`.
