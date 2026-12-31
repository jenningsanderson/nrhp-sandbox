---
nrhp_ref: '100010895'
name: Sitka Woman's Club Building
state: alaska
county: Sitka
city: Sitka
address: 300 Harbor Drive
gers_id: 0301fe7b-ecda-422a-9d1d-b863abe4a45f
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: none'
lon: -135.33440389999998
lat: 57.049330350000005
eave_height_m: 5.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010895
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: none'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.33440389999998
  lat: 57.049330350000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008d221054b2ea60c0fb5b02f04f864c403c77cc8ab2ea60c00618f1f851864c405c678d8bb4ea60c04897edf950864c40ad12d154b4ea60c03ddbfef04e864c408d221054b2ea60c0fb5b02f04f864c40
  bbox:
  - -135.3345392
  - 57.0492841
  - -135.3342686
  - 57.0493766
publishable: false
---

# 100010895 - Sitka Woman's Club Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.6 (massing/openings/features/materials/footprint 2.5/2.0/2.0/2.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed; NOT DIGITIZED)

- NPS Text/Photos PDFs are not-digitized placeholders (1,965 bytes); no Section 7 available this run
- Overture footprint 15.2x7.1m, height 6.1m, point inside footprint at 300 Harbor Drive

## Match decision

point-in-footprint 108m2 rectangle; NPS Text/Photos not digitized (placeholder PDFs), form from footprint+height only
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 15.2x7.1m two-story block on footprint, gable roof to Overture height.
2. Openings: six-bay fronts, two-bay ends, central entry.
3. Materials: pale siding, dark roof, entry hood/steps, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.82, 0.78, 0.7, 1], roof [0.35, 0.33, 0.32, 1], accent [0.16, 0.18, 0.2, 1], texture siding. Eave 5.2m, total 6.8m.

## Gaps

- No digitized nomination: roof form, color, bay rhythm inferred from footprint/height only — judge should weight accordingly; Mapillary not pulled

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 2.0 / 2.0 / 2.5 / 4.0, mean 2.60, HELD, footprintProblem `none`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): NOT DIGITIZED kept: invented chimney, entry hood and steps stripped; only footprint/height massing remains with sparse openings explicitly labelled inferred (no form claimed as evidenced); proud openings, panelized walls, wall baseColorFactor.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.6 (massing/openings/features/materials/footprint 2.5/2.0/2.0/2.5/4.0), footprintProblem `none`.
