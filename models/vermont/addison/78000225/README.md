---
nrhp_ref: '78000225'
name: Monkton Town Hall
state: vermont
county: Addison
city: Monkton
address: N of Monkton on Monkton Ridge Rd.
gers_id: 5e7e5bd0-778f-4fe4-bfef-8eb20a902d28
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented 32x45ft
  plan, large triangular sunburst gable opening, Doric door/globe and peaked 12/12 frames fix the stage-3
  size/disc discrepancy; still held because the three-bay side rhythm remains sparse in render and the
  resized block now sits inside the larger named footprint rather than filling it.
lon: -73.12422595
lat: 44.25392535
eave_height_m: 4.9
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000225
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Documented 32x45ft
    plan, large triangular sunburst gable opening, Doric door/globe and peaked 12/12 frames fix the stage-3
    size/disc discrepancy; still held because the three-bay side rhythm remains sparse in render and the
    resized block now sits inside the larger named footprint rather than filling it.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.12422595
  lat: 44.25392535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ccbe863bf24752c06ac18bbe822046402f641af2f44752c0b87878cf812046408fe21c75f44752c054ed89647e204640fb8adaa2f14752c0b998558e7f204640ccbe863bf24752c06ac18bbe82204640
  bbox:
  - -73.1243253
  - 44.2538572
  - -73.1241233
  - 44.25399
publishable: false
---

# 78000225 — Monkton Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Monkton Town Hall: 1-story wood-frame Greek Revival 3x3-bay 32x45ft, rubblestone foundation, slate gable roof, heavy entablature with partial gable returns (Sec.7).
- Doric corner pilasters, central six-panel door with Doric pilasters/peaked entablature/globe light, 12/12 windows with peaked frames, triangular gable opening.
- Square cupola blown down and not replaced; heavy chamfered octagonal interior columns noted.

## Match decision

confident (named Monkton Town Hall, score 52.4, 12.6m). Chosen 5e7e5bd0-778f-4fe4-bfef-8eb20a902d28 score 52.4, dist 12.6m,
area 160.4m2, Overture height None, name 'Monkton Town Hall',
evidence ['dist 12.6m', "name-sim 1.00 'Monkton Town Hall'"]. Anchor = footprint ring vertex-mean
(-73.12422595, 44.25392535), never the NRHP point [-73.12443346299995, 44.253802706000045].
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.9m/ridge 8.2m from 1 tall story; Overture height null.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof 3.0,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3.5). Identity: confident (named Monkton Town Hall, score 52.4, 12.6m).
Largest discrepancy: Block is 14.4x11.7m against documented 32x45ft (9.8x13.7m); large triangular sunburst gable opening is a small disc, central Doric door/globe light and peaked 12/12 frames barely read, side three-bay rhythm is largely blank/occluded.

Stage-5 changes, addressing that discrepancy first: Block resized to the documented 32x45 ft (9.8x13.7 m) plan inside the named footprint; small disc replaced by a large triangular sunburst gable opening with radiating trim rays; central door given Doric pilasters, peaked entablature and globe light; peaked frames + centre muntin bars added over the side 12/12 windows so the three-bay side rhythm reads.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
