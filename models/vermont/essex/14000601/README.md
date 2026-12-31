---
nrhp_ref: '14000601'
name: U.S. Inspection Station--Canaan, Vermont
state: vermont
county: Essex
city: Canaan
address: 387 VT 141
gers_id: 870f4127-d904-4058-9f9c-ee6c78a1f3a1
status: finished
held_reason: null
lon: -71.55995111666667
lat: 45.01191876666667
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000601
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -71.55995111666667
  lat: 45.01191876666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000177daaafd3e351c076b7fcd18181464034a7261cd5e351c0f184b9388581464069e55e60d6e351c0bac1ab40888146401a14cd03d8e351c07d0d1c2b8c81464079d1b249d9e351c089d57a1a8b814640753a90f5d4e351c0173f32c280814640177daaafd3e351c076b7fcd181814640
  bbox:
  - -71.5601372
  - 45.0117419
  - -71.5597953
  - 45.0120901
publishable: true
---

# 14000601 — U.S. Inspection Station--Canaan, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence

- 1.5-story side-gabled painted-brick Colonial Revival centre; 1-story four-bay clapboard garage wings with hipped roofs (Section 7).
- Flat metal porte-cochere on square posts centred in front; front now 3 bays with large 12-unit windows and centre entry.
- Rear paired 12/12 sash, 4-bay shed dormer with brick chimney; roll-up garage doors, marble plaque/keystones.
- Photos in Text PDF pp.17-19 (2006); Photos PDF is the not-digitized placeholder.

## Match decision

Assumptive match (flagged): nearest footprint 870f4127 at 18.8m (score 21.2, below 34) on VT 141, named 'U.S. Customs and Border Protection'; 40.9x7.1m programme (centre + two 4-bay garage wings) matches Section 7. Adjacent eb40775b (33.6m) explicitly rejected as the building and reassigned as the porte-cochere canopy footprint, modelled with it. Other candidates are neighbours across the road. Anchor = footprint ring vertex-mean (-71.55995111666667, 45.01191876666667), never
the NRHP point (-71.55979012099993, 45.01158339500006). Identity: assumptive (nearest <=25m, matching road VT 141, CBP name).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.6m,
   total 8.6m (see height note in `sculpt.py`).
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks.
