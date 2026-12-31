---
nrhp_ref: '80000423'
name: Larrabee's Point Complex
state: vermont
county: Addison
city: Shoreham
address: SW of Shoreham
gers_id: 7761fb31-be18-4ec4-8a11-51b5bceb2613
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Recessed brick semicircular
  arch with trim/inner arch, raised 1823 date panel, attic pulley/wheel and 12/12-over-12/8 muntins fix
  the stage-3 absent-arch/pulley discrepancy; still held because the arch renders as a garbled dark recess,
  sash remain generic, and the brick Greek Revival house/wharf in the complex are excluded.
lon: -73.37645090000001
lat: 43.855683150000004
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000423
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Recessed brick
    semicircular arch with trim/inner arch, raised 1823 date panel, attic pulley/wheel and 12/12-over-12/8
    muntins fix the stage-3 absent-arch/pulley discrepancy; still held because the arch renders as a garbled
    dark recess, sash remain generic, and the brick Greek Revival house/wharf in the complex are excluded.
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
footprint_problem: 'complex: stone store only; brick house/wharf/ferry dock not modelled'
sculpt: sculpt.py
anchor:
  lon: -73.37645090000001
  lat: 43.855683150000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a74bd23195852c05792e11d85ed4540788a0bf6155852c0620c512a86ed4540f5914a67165852c0902859f388ed4540e77bfc94195852c0b53286de87ed45406a74bd23195852c05792e11d85ed4540
  bbox:
  - -73.3765614
  - 43.8556249
  - -73.3763404
  - 43.8557419
publishable: false
---

# 80000423 — Larrabee's Point Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Larrabee's Point stone store/warehouse 1823: three-story random-course gray limestone, 3x2 bays, slate gable roof, plain wooden cornice projecting at gable peak (Sec.7).
- Recessed brick semi-circular arch with raised 1823 date panel, original 12/12 third-story and 12/8 lower sash, attic pulley/wheel at west gable.
- Brick Greek Revival house c.1835 2.5-story 4x4-bay in complex is separate footprint, not modelled; chosen footprint is stone store.

## Match decision

matched (score 58.1, 11.9m, polygon overlap). Chosen 7761fb31-be18-4ec4-8a11-51b5bceb2613 score 58.1, dist 11.9m,
area 154.2m2, Overture height 10.1, name None,
evidence ['dist 11.9m', 'polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-73.37645090000001, 43.855683150000004), never the NRHP point [-73.37622656918022, 43.85558882746289].
Footprint problem: complex: stone store only; brick house/wharf/ferry dock not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m/ridge 11.6m from 3 stories; Overture height 10.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.5,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 3.0). Identity: matched (score 58.1, 11.9m, polygon overlap).
Largest discrepancy: Three-story stone store massing reads, but recessed brick semicircular arch with 1823 date panel and attic pulley/wheel are absent, 12/12 over 12/8 sash are generic, and the brick Greek Revival house/wharf in the complex are excluded.

Stage-5 changes, addressing that discrepancy first: Recessed brick semicircular arch added to the stone store front with trim arch surround and inner door arch, raised plain 1823 date panel above it, and the attic pulley beam + wheel at the west gable; 12/12-over-12/8 sash given muntin bars. Brick Greek Revival house/wharf remain excluded from the complex model.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
