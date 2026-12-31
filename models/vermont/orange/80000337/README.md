---
nrhp_ref: '80000337'
name: Newton, Marvin, House
state: vermont
county: Orange
city: Brookfield Center
address: Ridge Rd.
gers_id: fbdb237d-81af-4a95-a9ce-a80cdd11fc81
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Flush no-overhang
  cornice, frontispiece transom and regular rear/ell bays fix the stage-3 discrepancy with no regression
  to the 5x2-bay massing, 12/12 rhythm or weathered unpainted clapboard vs the stage-3 render/photo; still
  held because the frontispiece remains plain pilasters/entablature shelf, rear/ell openings are generic
  inferred rhythm, wall panelization diagonals show in the render, and identity/footprint remain assumptive
  with the ell-inclusive 172 m2 outline only loosely filled.
lon: -72.6016067
lat: 44.024087900000005
eave_height_m: 5.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000337
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Flush no-overhang
    cornice, frontispiece transom and regular rear/ell bays fix the stage-3 discrepancy with no regression
    to the 5x2-bay massing, 12/12 rhythm or weathered unpainted clapboard vs the stage-3 render/photo;
    still held because the frontispiece remains plain pilasters/entablature shelf, rear/ell openings are
    generic inferred rhythm, wall panelization diagonals show in the render, and identity/footprint remain
    assumptive with the ell-inclusive 172 m2 outline only loosely filled.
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
footprint_problem: assumptive identity (score<34); outline includes rear ell; main block+ell modelled
  inside
sculpt: sculpt.py
anchor:
  lon: -72.6016067
  lat: 44.024087900000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000042f2295b7f2652c03d789219140346400cb155dd7e2652c048beb78e16034640408a952c822652c0770e0aef17034640b7baf7cb822652c055a0bbc914034640e88c83a6802652c05b913de713034640bedfc380802652c072b966971403464042f2295b7f2652c03d78921914034640
  bbox:
  - -72.6017332
  - 44.0240449
  - -72.6014932
  - 44.0241679
publishable: false
---

# 80000337 — Newton, Marvin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 3.3, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

c.1835 Marvin Newton House, late vernacular Federal, 2.5 stories 5x2 bays, symmetrical, gable roof standing seam over shingles, no eaves overhang, molded cornice short flush returns, original 12/12 sash plain surrounds, central frontispiece pilasters+entablature+transom, south kitchen entrance, clapboard unpainted/weathered, 1-story rear ell 1854, carriage shed rear-left moved 1970 noncontributing (Sec.7, not modelled as historic). Photo 1 viewed looking east: weathered boards, 5-bay front, side 2 bays, chimney.

## Match decision

assumptive nearest 8.2m score 31.8 (<34) on Ridge Rd, size 172m2 incl. ell vs main block; larger b5da5355 (27.3m) rejected. Anchor = footprint ring vertex-mean (-72.6016067, 44.024087900000005), never
the NRHP point (-72.60139140999996, 44.02412322200007).
Footprint problem: assumptive identity (score<34); outline includes rear ell; main block+ell modelled inside.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.8m,
   total 9.4m. Eave 5.8m, gable ridge 8.6m, south chimney 9.4m; Overture height 8.5m near ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Removed the projecting trim eave band for the documented flush, no-overhang cornice (roof overhang cut to 0.06m, short flush returns); added the frontispiece transom under a raised entablature shelf between full-height pilasters; added regular rear-elevation bays flanking the ell and ell side windows so rear/ell elevations are no longer blank. Assumptive identity and ell-inclusive outline remain flagged, unchanged. Candidate bytes 164015, sha256 e2a70de3a5bcf16a1478c998d84704962f2a8e7836bf17630ba2e28c36d3b22c.
