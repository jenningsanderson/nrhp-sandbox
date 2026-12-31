---
nrhp_ref: '85002996'
name: Towner County Courthouse
state: north-dakota
county: Towner
city: Cando
address: Second St. S
gers_id: ffa2e16c-be0d-46e1-9b7e-2adb22bdce0f
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; West-block windows/vault
  openings added, but roofs uniformly dark and wheat brick too pale; gable lettering absent.
lon: -99.2057420952381
lat: 48.493388599999996
eave_height_m: 10.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002996
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; West-block windows/vault
    openings added, but roofs uniformly dark and wheat brick too pale; gable lettering absent.
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 2.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.2057420952381
  lat: 48.493388599999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000009edd109928cd58c05efd8e97243f48409edd109928cd58c064ce33f6253f4840c806d2c526cd58c064ce33f6253f4840c806d2c526cd58c086281543283f48409edd109928cd58c086281543283f48409edd109928cd58c0503d2d9a293f48403ee9448229cd58c0503d2d9a293f48403ee9448229cd58c0489c5fde2d3f4840252b757f2bcd58c0489c5fde2d3f4840252b757f2bcd58c0503d2d9a293f48406b161eea2dcd58c0503d2d9a293f48406b161eea2dcd58c0807f4a95283f4840d60e90792ecd58c0807f4a95283f4840d60e90792ecd58c0b1998ddf253f48406b161eea2dcd58c0b1998ddf253f48406b161eea2dcd58c05efd8e97243f48401fca61412bcd58c05efd8e97243f48401fca61412bcd58c0ed2d4036243f484008e753c72acd58c0ed2d4036243f484026a4da4c2acd58c0ed2d4036243f484026a4da4c2acd58c05efd8e97243f48409edd109928cd58c05efd8e97243f4840
  bbox:
  - -99.2059616
  - 48.4932926
  - -99.2054915
  - 48.4935873
publishable: false
---

# 85002996 — Towner County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Text p.1 read; Photos p.1 viewed (from south, 1985))

- 1898 Queen Anne courthouse, four floors incl. raised basement+attic, cut-stone flared foundation, wheat-coloured brick, asymmetrical facade, irregular plan/complex roofline.
- Three bays: narrow central entryway, massive west block, smaller east block; one-story vaults flank east/west bays; major hipped roof with converging gables; varied 1/1, 1/1-with-transom, multi-pane windows.
- Bell tower above entry lost, replaced by simple gable roof complementing large-bay gable and hipped dormer of smaller bay; chimneys reduced. Photo from south: west gabled block with five upper windows, arched entry, stone basement.

## Match decision

Chosen ffa2e16c score90 point-in-footprint; complex outline incl. rear wing and side vaults, modelled as documented blocks. Anchor = footprint ring vertex-mean (-99.2057420952381, 48.493388599999996), never the
NRHP point (-99.20594055199996, 48.49341634500007). Identity: confident.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; West eave 10m/gable 13.2m, east eave 9m from 4 floors+photo; Overture height 7.25m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

One-storey east/west vaults given regular openings, door and cornice bands (no longer blank boxes); west gable lettering band enlarged, five upper windows widened, wheat brick deepened and roof lightened vs the south photo. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
