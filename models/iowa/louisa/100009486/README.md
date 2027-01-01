---
nrhp_ref: '100009486'
name: Fairview Church and Cemetery
state: iowa
county: Louisa
city: Wapello
address: 11501 Co Rd H22
gers_id: 2458138d-c2af-4a21-91ee-0b7c4b23a4d9
status: held
held_reason: "Independent re-judge stage 5 below bar, substitute-source/text-only: NPS nomination not digitized, no photo viewed; tower/belfry/window form inferred, sash shards, cemetery not modelled"
footprint_problem: one-of-several
lon: -91.15015298
lat: 41.0873867
eave_height_m: 4.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009486
  nomination_digitized: not-digitized (Text+Photos placeholders, judge paced fetch 2026-12-31)
quality:
  verdict: HELD
  mean_score: 2.60
  scores: {massing_roof: 3, openings_bays: 2, features: 2, materials_color: 3, footprint_fit: 3}
  footprint_problem: one-of-several
  held_reason: "Independent re-judge stage 5 below bar, substitute-source/text-only: NPS nomination not digitized, no photo viewed; tower/belfry/window form inferred, sash shards, cemetery not modelled"
  review_status: "independent re-judge stage 5 2026-12-31 (Iowa W2-9, not sculptor); see JUDGE.md"
  evidence_gap: "TEXT-ONLY / substitute source: NPS Text and Photos PDFs are not-digitized placeholders (paced fetch by judge). Judged against sculptor-cited local church history (1905 frame, H. O. Pease plans, bell in belfry) + footprint only. NOT photo-reviewed; unseen elevations undocumented."
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.15015298
  lat: 41.0873867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000003a18fbdc9ac956c0f9821612308b44404b9759df9bc956c0353fa319308b444057b840dd9bc956c0402fdcb9308b4440f7c0d88c9dc956c08e2848c7308b4440867bc0979dc956c03c365daa2d8b44400a945ee59ac956c0b38064952d8b44403a18fbdc9ac956c0f9821612308b4440
  bbox: [-91.1502437, 41.0873286, -91.1500771, 41.0874261]
publishable: false
---

# 100009486 - Fairview Church and Cemetery

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with evidence.
No generic generator, no photo textures. County index not edited by the
sculptor; coordinator folds status/GERS reassignment in. Status: **held** (independent re-judge stage 5, mean 2.60, HELD; see below).

## Evidence

1905 frame replacement (H. O. Pease plans, similar to Harrison Church) on 1855 site, bell in belfry, enlarged basement (local church history; nomination pdfhost 503, no photo viewed). Cemetery not modelled.

## Match decision

Index match 2458138d kept (135 m2, 13.8x10.5 m, NE entry bump read as entry/belfry tower). footprintProblem: none. Anchor is the footprint ring vertex-mean
(-91.15015298, 41.0873867), embedded in
`sculpt.py` as FOOTPRINTS + WKB. Geometry from
`hidden_files/iowa-2026-12-31/overture-iowa-w123.json`.

## Stages

1 massing: sanctuary gable + NE tower/pyramid/cross. 2 openings: gothic sash, door, belfry arches. 3 materials: white clapboard, trim bands/corner boards, steps; wall baseColorFactor written.

## Independent judge (2026-12-31, Iowa W2-9)

Mean 2.80 (massing 3, openings 3, features 2, materials 3, footprint 3), verdict **HELD**, status `held`, footprintProblem `one-of-several`. Full review in `JUDGE.md`. TEXT-ONLY / substitute source: NPS Text and Photos PDFs are not-digitized placeholders (paced fetch by judge). Judged against sculptor-cited local church history (1905 frame, H. O. Pease plans, bell in belfry) + footprint only. NOT photo-reviewed; unseen elevations undocumented.

## Stage-5 fix (2026-12-31, held pending re-judge)

TEXT-ONLY (Fairview photos not cached/not digitized): no new invented detail; sash/belfry regularised to rect, tower tied into sanctuary mass, regular gable window. Tower/window form still unverified — photo still needed before any pass claim. Candidate = stage 5. Wall `baseColorFactor` written (wall_color_from_stage=3); extras stage 5 / held-pending-re-judge; `rounds/stage-5.gltf` = `candidate.gltf`; `render.png` re-rendered. Prior judge scores/verdict above unchanged until independent re-judge.

## Independent re-judge — stage 5 (2026-12-31, Iowa W2-9)

Mean 2.60 (massing 3, openings 2, features 2, materials 3, footprint 3), verdict **HELD**, status `held`, footprintProblem `one-of-several`, publishable false. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3 — not met. Full review in `JUDGE.md`. No sculpt edits by judge; county index not edited by judge (coordinator folds status/quality/footprint in).
