---
nrhp_ref: '85002977'
name: Adams County Courthouse
state: north-dakota
county: Adams
city: Hettinger
address: 600 Adams Ave.
gers_id: cdfeaeee-a3ea-490e-b38f-89cb22948df1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Centre bays/piers
  strengthened and ground floor corrected, but five arched/fanlight top-floor bays still not clearly readable
  vs south photo.
lon: -102.63489154999999
lat: 46.00158245
eave_height_m: 12.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002977
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Centre bays/piers
    strengthened and ground floor corrected, but five arched/fanlight top-floor bays still not clearly
    readable vs south photo.
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -102.63489154999999
  lat: 46.00158245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000262834ff9ea859c0fcf95ba73600474076f7a523a5a859c0eabc7ca136004740b7b82121a5a859c06405bf0d3100474067e9affc9ea859c076429e1331004740262834ff9ea859c0fcf95ba736004740
  bbox:
  - -102.6350793
  - 46.001497
  - -102.6347038
  - 46.0016679
publishable: false
---

# 85002977 — Adams County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Text pp.1-2 read; Photos p.1 viewed (from south, 1984))

- Three stories+basement, repressed Hebron brick, white limestone foundation, flat roof (1928-29, Ira Rush).
- Wide central portion set back from and elevated above side bays; base / dark-brick main floor / upper two floors / projecting stone cornice.
- Frieze 'ADAMS COUNTY COURT HOUSE' with four-petal medallions; main bay paired 1/1 sash, fanlights above upper courtroom windows; stone sills/spandrels/door frame.
- Photo from south: five central bays, arched top-floor windows, lower side wings, dark ground floor, centre entry.

## Match decision

Chosen cdfeaeee score115 point-in-footprint, name-sim 1.00; 29.0x18.8m rectangle. Rejected f1d0b9b1 (25m) etc. as neighbours. Anchor = footprint ring vertex-mean (-102.63489154999999, 46.00158245), never the
NRHP point (-102.63486887899995, 46.00153246800005). Identity: confident.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 12.2m/central 13.0m from 3 stories+basement in photo; Overture height 6.35m rejected as ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Five central arched bays made readable with stone piers between bays and fanlight trim over each arch (centre stays documented set-back); near-black basement lightened to dark brick over a white limestone foundation band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
