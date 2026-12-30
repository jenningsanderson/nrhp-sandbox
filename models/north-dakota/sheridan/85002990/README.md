---
nrhp_ref: '85002990'
name: Sheridan County Courthouse
state: north-dakota
county: Sheridan
city: McClusky
address: 215 E. Second St.
gers_id: 3419abbb-7e42-44b7-a0bb-39980759e4a7
status: finished
held_reason: null
lon: -100.4405871
lat: 47.4844557
eave_height_m: 12.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002990
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -100.4405871
  lat: 47.4844557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017f549ee301c59c06eb76e9406be4740f7cf2e3a341c59c06eb76e9406be4740f7cf2e3a341c59c0ef247db5febd474017f549ee301c59c0ef247db5febd474017f549ee301c59c06eb76e9406be4740
  bbox:
  - -100.4406877
  - 47.4843356
  - -100.4404865
  - 47.4845758
publishable: true
---

# 85002990 — Sheridan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Text p.1 read; Photos p.1 viewed (from west, 1985))

- 1938-40 Art Deco/Moderne, four floors, 52x88ft steel-reinforced concrete, flat slab roof, decorative parapet and lintel pattern, five-bay composition, middle three bays extend slightly beyond front/roof planes.
- Frieze 'SHERIDAN COUNTY COURT HOUSE'; spandrels simple vertical lines; no visible alterations at nomination.
- Photo from west: three floors above grade, paired windows per bay, centre double doors, plain concrete.

## Match decision

Chosen 3419abbb score90 point-in-footprint; 15.1x26.6m = documented 52x88ft (15.8x26.8m). Anchor = footprint ring vertex-mean (-100.4405871, 47.4844557), never the
NRHP point (-100.44059549599996, 47.48446497500004). Identity: confident.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave/parapet 12.5-13.2m, 3 floors+raised basement in photo; Overture height 8.52m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Five-bay paired-window grid strengthened on the long west facade with piers, spandrel vertical lines and frieze lettering band, and the paired grid/spandrels/piers carried to the long east elevation so neither long elevation is blank. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
