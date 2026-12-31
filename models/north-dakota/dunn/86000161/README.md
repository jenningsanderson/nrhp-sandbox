---
nrhp_ref: '86000161'
name: Saints Peter and Paul Church
state: north-dakota
county: Dunn
city: New Hradec
address: N/A
gers_id: 58a652a6-78e5-4bd2-9e83-f87fd18cb7a6
status: finished
held_reason: null
lon: -102.8838668
lat: 47.00050481666667
eave_height_m: 7.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000161
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -102.8838668
  lat: 47.00050481666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dcfe4b088cb859c07f9b6ad212804740d853612294b859c0b5f6e39b12804740de58501894b859c0b05989d40f80474079aae8b493b859c06f980dd70f80474026ac8db193b859c05e47c1f80e8047408f05e0fa8bb859c0fe6c9a2d0f804740dcfe4b088cb859c07f9b6ad212804740
  bbox:
  - -102.8840414
  - 47.0004569
  - -102.8835437
  - 47.0005744
publishable: true
---

# 86000161 — Saints Peter and Paul Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; Photos pp.1,3,5 viewed (from SW ca.1920/1948))

- 1917 church/school 46x110ft rectangle: school east 38ft, church west 72ft; poured-concrete foundation 4ft incised as cut stone; buff/medium-brown brick, Gothic/Tudor arched tracery, buttresses, brick label molding, asphalt-shingled gable roof.
- Church entrance oak doors in corbelled Tudor arch, triple Tudor windows above in semi-elliptical arch, circular motif at gable peak/ends; bell tower louver windows, wood-shingled octagonal spire over brick dentils.
- East school end projecting gabled bays/gablets; enclosed wood entry to basement on south.

## Match decision

Chosen 58a652a6 score61.6, 3.4m, name-sim 1.00; footprint 37.6x12.3m vs documented 33.5x14.0m. Anchor = footprint ring vertex-mean (-102.8838668, 47.00050481666667), never the
NRHP point (-102.88394381999996, 47.00059980100008). Identity: confident.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.5m/ridge 11.5m/spire 17.5m from photos + 46ft width; Overture height 6.67m is eave-scale ML.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Spire slimmed and raised (cross adjusted); east school end given three projecting gabled bays/gablets with arched windows and a deeper south school bay with triple arched windows; buttresses stepped and attached to the wall. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
