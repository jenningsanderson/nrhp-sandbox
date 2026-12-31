---
nrhp_ref: '83004229'
name: Allenwood Farm
state: vermont
county: Washington
city: Plainfield
address: US 2
gers_id: c1a26c3b-b3e2-4e4a-a4ec-0776a6292b1e
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Grounded white clapboard
  wing with smaller section, wraparound porch with posts/rails, second chimney and regularised 5x3 rhythm
  fix the stage-3 merged red block/floating canopy discrepancy with no regression; still held because
  identity is weak/assumptive at 20.3m with wing projecting beyond footprint, main block reads elongated,
  and porch roof is a dark slab.
lon: -72.43316089999999
lat: 44.27849595
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004229
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Grounded white
    clapboard wing with smaller section, wraparound porch with posts/rails, second chimney and regularised
    5x3 rhythm fix the stage-3 merged red block/floating canopy discrepancy with no regression; still
    held because identity is weak/assumptive at 20.3m with wing projecting beyond footprint, main block
    reads elongated, and porch roof is a dark slab.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: weak score (19.7); wing outside footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.43316089999999
  lat: 44.27849595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009bfcbbe3b91b52c0214c9bbba7234640770c3444ba1b52c0ff81284ea42346405ab741edb71b52c065051ac7a32346407ea7c98cb71b52c087cf8c34a72346409bfcbbe3b91b52c0214c9bbba7234640
  bbox:
  - -72.4332438
  - 44.2784356
  - -72.433078
  - 44.2785563
publishable: false
---

# 83004229 — Allenwood Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.4, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Allenwood Farm: 1827 brick Classic Cottage farmhouse, 5x3 bays, 1.5 stories, eaves-front gable roof, recessed smaller wood-frame wing east with yet smaller clapboarded section (Section 7).
- Wing log construction under clapboard, wraparound Queen Anne porch with turned posts; farm outbuildings/barn separate, not modelled.
- Footprint square 11.8m matches main brick block; wing modelled projecting east beyond footprint, flagged.

## Match decision

reassigned-assumptive: nearest footprint c1a26c3b at 20.3m, square plan matching 5x3-bay cottage; second candidate 66m2 rejected. Chosen c1a26c3b-b3e2-4e4a-a4ec-0776a6292b1e score 19.7, dist 20.3m,
area 135.8m2, Overture height None, name None,
evidence ['dist 20.3m']. Anchor = footprint ring vertex-mean
(-72.43316089999999, 44.27849595), never the NRHP point [-72.43348973899998, 44.27840688300006].
Footprint problem: weak score (19.7); wing outside footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.2m from 1.5 stories; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Recessed clapboard wing rebuilt as a grounded white-clad block (it floated) with a yet-smaller section, distinct from the brick cottage; wraparound Queen Anne porch with decks, turned posts and rails added front and side instead of a floating canopy; second chimney added and the 5x3-bay rhythm regularised. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 284939, sha256 9246f78c1b6003659df48771c9b3d8cb8e3e36be2a85222946bd8ccd9e325d01.
