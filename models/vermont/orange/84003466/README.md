---
nrhp_ref: '84003466'
name: Peabody Library
state: vermont
county: Orange
city: Thetford
address: VT 113
gers_id: c6a4db46-1c15-4970-8181-96538bc1c696
status: finished
held_reason: null
lon: -72.26071095
lat: 43.8854266
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003466
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.26071095
  lat: 43.8854266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e7fd7f9cb01052c02161736957f14540f9c4950eb11052c09fa234e554f14540dcfc755dae1052c00ba1dee753f14540cb3560ebad1052c08c5f1d6c56f14540e7fd7f9cb01052c02161736957f14540
  bbox:
  - -72.2608067
  - 43.8853731
  - -72.2606152
  - 43.8854801
publishable: true
---

# 84003466 — Peabody Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination evidence. **Sculptor only — awaiting independent judge; no
score claimed. Status held PENDING.**

## Evidence

1867 Peabody Library, Greek Revival temple form + Italianate overlay, diminutive wood-frame clapboard 1.5 stories, rectangular 3 bays eaves sides and 3 bays west gable facade, granite slab foundation, asphalt gable roof, interior chimney east ridge (Sec.7). West portico three bays beneath pedimented gable full entablatures, paneled chamfered pillars on pedestals, frieze library name raised letters (plain band modelled), clapboard tympanum oculus radiating muntins, oversized triple-hung 6/6/6 sash flanking double-leaf entrance, louvered shutters, quoins, footed sills, heavy entablatures; sides 6/6; rear two bays + furnace shed. White, black shutters. Photos 1-2 viewed.

## Match decision

named 'George Peabody Library', score 55.4, 4.9m. Anchor = footprint ring vertex-mean (-72.26071095, 43.8854266), never
the NRHP point (-72.26065338999996, 43.88532961400006).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.2m,
   total 8.8m. Eave 5.2m, gable ridge 8.4m, east chimney 8.8m; Overture height 9.1m near ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Candidate bytes 137740, sha256 a3e282c8c72e2692bd6b0f226f9ba0613100356f2d98841dd79ce426d5854e3c.
