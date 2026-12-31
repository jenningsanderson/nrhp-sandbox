---
nrhp_ref: '88002656'
name: Waits River Schoolhouse
state: vermont
county: Orange
city: Waits River
address: VT 25 N of Waits River
gers_id: 99070756-38db-4868-8a1e-b9434fca7227
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Southeast bank of
  seven upper 2/2 and three oversized lower 12/12 windows now reads in full, rear concrete-block chimney
  is a full-height light stack, pavilion attic is paired, porch posts/apron added and dark clapboard renders
  dark, with no regression to hipped massing/pavilion vs stage 3; still held because the pavilion side
  is a largely blank dark mass, rear second-story door/porch-stair and removed-window outlines are absent,
  and the outline only covers the main block with pavilion/porch projecting to its edge.
lon: -72.28549685
lat: 44.091612
eave_height_m: 7.0
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002656
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Southeast bank
    of seven upper 2/2 and three oversized lower 12/12 windows now reads in full, rear concrete-block
    chimney is a full-height light stack, pavilion attic is paired, porch posts/apron added and dark clapboard
    renders dark, with no regression to hipped massing/pavilion vs stage 3; still held because the pavilion
    side is a largely blank dark mass, rear second-story door/porch-stair and removed-window outlines
    are absent, and the outline only covers the main block with pavilion/porch projecting to its edge.
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
footprint_problem: outline 126m2 is main block; pavilion/porch modelled projecting front within/just beyond
  outline edge
sculpt: sculpt.py
anchor:
  lon: -72.28549685
  lat: 44.091612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000012088552451252c01f9f909db70b4640e3b732f2431252c07782fdd7b90b464030078bd4451252c0b24cbf44bc0b464047150f39471252c05969520aba0b464012088552451252c01f9f909db70b4640
  bbox:
  - -72.2855971
  - 44.091541
  - -72.2853971
  - 44.091683
publishable: false
---

# 88002656 — Waits River Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 2.9, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

1914 Waits River Schoolhouse/Grange hall, 2-story 3x3 bay vernacular Colonial Revival, rectangular block hipped roof, central 2-story pavilion front with 1-story single-bay entry porch square posts/clapboard apron/cornice returns, poured concrete+block full basement, rear concrete-block chimney, clapboard walls dark with white trim in photos, standing-seam metal roofs, water table/corner boards/frieze/boxed cornice (Sec.7). Southeast bank seven 2/2 upper (1954) + three oversized 12/12 lower (1931); paired/single 2/2 elsewhere, attic paired in pavilion peak, basement double doors front. Photos 1-4 viewed.

## Match decision

score 39.9, 0.1m from NRHP point, nearest. Anchor = footprint ring vertex-mean (-72.28549685, 44.091612), never
the NRHP point (-72.28550157499996, 44.09155298600007).
Footprint problem: outline 126m2 is main block; pavilion/porch modelled projecting front within/just beyond outline edge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.0m,
   total 10.7m. Eave 7.0m, hipped metal ridge 10.4m; Overture height 10.7m matches total. Pavilion gable to 10.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Panelized walls so the southeast bank of seven upper 2/2 and three oversized lower 12/12 windows reads in full instead of being occluded by a wall-triangulation triangle; rear concrete-block chimney rebuilt as a full-height trim-material exterior stack; pavilion attic now the documented paired windows; square porch posts with clapboard apron; dark clapboard now renders dark (wall baseColorFactor, dark-glass accent, white trim). Candidate bytes 194274, sha256 9c27ade6c2f8de90e9d5e4b79293359ea47def85fa69602cbfbfa74fb6c1bcce.
