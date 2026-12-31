---
nrhp_ref: '02000663'
name: King Block
state: vermont
county: Orleans
city: Barton
address: 117 High St.
gers_id: a40db55e-e6be-448b-8a8d-1a67ca1474e3
status: finished
held_reason: null
lon: -72.1769363
lat: 44.749444275
eave_height_m: 9.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000663
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.1769363
  lat: 44.749444275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c930843530b52c0eff32911f25f4640c8ab1853550b52c07f86376bf05f464088693a96520b52c0eef8e582e95f46400c512a86500b52c0f325af29eb5f46404c930843530b52c0eff32911f25f4640
  bbox:
  - -72.1770828
  - 44.7493137
  - -72.1767898
  - 44.7495748
publishable: true
---

# 02000663 — King Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Three-story 12x3-bay clapboard tenement, long rectangular wood frame on full-height basement/concrete foundation, east-facing front on High St.
- Southern three bays under east-west gable roof, northern nine under nearly flat roof intersecting gable slope; asphalt/EPDM roofing, wide eaves, beaded frieze, corner boards.
- Four evenly spaced front entry doors with gable-hooded stoops; rear multi-level wooden porch full length, turned/chamfered posts, stick railing. Photos 1-3 front/rear/south.

## Match decision

Chosen a40db55e score49.2 name-sim 1.00 dist15.8m, 26.9x11.6m = 12x3-bay tenement; neighbours rejected by name/size. Anchor = footprint ring vertex-mean (-72.1769363, 44.749444275), never the
NRHP point (-72.17678280999996, 44.74920393800005). Identity: confident (name-sim 1.00, 15.8m).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.8m/gable ridge 12.4m from 3-story (2 + exposed basement) block in photos; Overture height 11.0m corroborates.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
