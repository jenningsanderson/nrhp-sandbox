---
nrhp_ref: '96001519'
name: Chipman's Point
state: vermont
county: Addison
city: Orwell
address: Jct. of VT 73A and Chipman Point Rd.
gers_id: dda7dfa8-808a-40fc-88c8-3c51ea028190
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Walls shrunk to
  13x8m for the 106m2 footprint, proud two-story limestone foundation with ashlar courses/watertable and
  explicit 4-bay south/3-bay north/3-bay gable rhythm fix the stage-3 all-brick/overshoot discrepancy;
  still held because ashlar courses render as a garbled grid, bay rhythm is plain, and second warehouse/inn
  ruins are excluded.
lon: -73.3751359
lat: 43.799835900000005
eave_height_m: 10.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001519
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Walls shrunk to
    13x8m for the 106m2 footprint, proud two-story limestone foundation with ashlar courses/watertable
    and explicit 4-bay south/3-bay north/3-bay gable rhythm fix the stage-3 all-brick/overshoot discrepancy;
    still held because ashlar courses render as a garbled grid, bay rhythm is plain, and second warehouse/inn
    ruins are excluded.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
footprint_problem: 'complex: one warehouse only; second warehouse/inn ruins/landing not modelled'
sculpt: sculpt.py
anchor:
  lon: -73.3751359
  lat: 43.799835900000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c928852f025852c0a0692edc5ee64540e29e9dc2005852c08d96a88361e6454052de7d44025852c00f417a2f63e645403a6865b1035852c02214008860e64540c928852f025852c0a0692edc5ee64540
  bbox:
  - -73.3752254
  - 43.7997699
  - -73.3750464
  - 43.7999019
publishable: false
---

# 96001519 — Chipman's Point

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Chipman's Point warehouse: four-story, two-story limestone foundation + two-story common-bond brick upper, three bays gable walls, four bays south eaves, three north (Sec.7).
- Ashlar stone, 6/6 and 2/2 sash, white trim, small brick tapered chimney, grey/green/red slate gable roof.
- Second stone warehouse taller/narrower and inn ruins/ferry landing in complex are separate/not modelled; chosen footprint is larger warehouse.

## Match decision

confident (score 53.6, 5.9m, polygon overlap). Chosen dda7dfa8-808a-40fc-88c8-3c51ea028190 score 90.0, dist 0.0m,
area 106.3m2, Overture height 12.2, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.3751359, 43.799835900000005), never the NRHP point [-73.37511892199996, 43.79982614800008].
Footprint problem: complex: one warehouse only; second warehouse/inn ruins/landing not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.6m/ridge 13.6m from four stories; Overture height 11.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 3.0,
openings_bays 2.5, features 2.5, materials_color 2.5,
footprint_fit 2.0). Identity: confident (score 90.0, point-in-footprint, polygon overlap).
Largest discrepancy: All-brick walls erase the two-story limestone foundation under two-story brick upper warehouse; 18x10m walls (180m2) far exceed the 106m2 footprint, documented 4-bay south/3-bay north and 3-bay gable rhythm does not read, second warehouse/inn ruins excluded.

Stage-5 changes, addressing that discrepancy first: Walls shrunk from 18x10 m to 13x8 m to fit the 106 m2 footprint; two-story limestone foundation made proud of the brick upper warehouse with ashlar course strips and a watertable band at the material change; documented bay rhythm made explicit (4-bay south, 3-bay north, 3-bay gables). Second warehouse/inn ruins remain excluded.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
