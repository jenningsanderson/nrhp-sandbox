---
nrhp_ref: '97000025'
name: South Stone School House
state: vermont
county: Grand Isle
city: Isle LaMotte
address: VT 129, jct. with Quarry Rd.
gers_id: 0644bcb4-7374-4b38-981f-4b464affbd85
status: finished
held_reason: null
footprintProblem: none
lon: -73.343849575
lat: 44.851884975
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000025
quality:
  verdict: PASS
  score: 4.1
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 4.0
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -73.343849575
  lat: 44.851884975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a081fd7c005652c02a406f850b6d464052de7d44025652c06be745370c6d4640a57d18c6025652c0cbb3379d096d4640be8003ff005652c0f54c8aea086d4640a081fd7c005652c02a406f850b6d4640
  bbox:
  - -73.3439193
  - 44.8518346
  - -73.3437798
  - 44.8519353
publishable: true
---

# 97000025 — South Stone School House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the
nomination photos. **Sculptor only — held pending independent judge; no
score claimed.** footprintProblem: none

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- c.1842 one-room solid-masonry schoolhouse, 1.5-story vernacular, rectangular 2x2-bay eaves-front plan, 4-in-12 asphalt gable roof on wood trusses, shallow wood box cornice, no returns.
- Random-range ashlar quarry-faced stone walls with galleting, larger alternating corner stones, irregular stone lintels, no exterior window casings.
- Two 6/6 double-hung wood sash evenly spaced on each of north, west and south facades with peaked lintels.
- Windowless east facade with large 1925 stone chimney built onto its centre; only entry at north end of east facade, solid stone threshold/jambs/lintel, vertical-plank door, box light above.
- Photos: austere stone box, tall exterior chimney dominating east gable, plain sash, no porch (removed pre-1940).

## Match decision

Chosen 0644bcb4 score62.8 name-sim 1.00 'South Stone School House', 2.2m, 81.5m2. Rejected b6fc249c 'Dube Blacksmith Shop' (22.2m, moved to site 1962, non-contributing) and cabin candidate. Anchor = footprint ring vertex-mean (-73.343849575, 44.851884975),
never the NRHP point (-73.34393150599993, 44.85189732500004).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.6m/ridge 5.9m (1.5-story, 4-in-12 roof, photos); stone chimney to 7.0m. Overture height 5.9m equals ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
