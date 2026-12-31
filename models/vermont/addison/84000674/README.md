---
nrhp_ref: '84000674'
name: Stagecoach Inn
state: vermont
county: Addison
city: Leicester
address: U.S. 7
gers_id: f5559488-c816-444c-adea-27791afc96a2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Open two-story recessed
  porch with four Doric columns per story, upper rail and pilastered centre entry fix the stage-3 solid-slab
  discrepancy; still held because identity is reassigned 95.3m from the point, ell dormers are crude,
  the massive central chimney is an oversize dark shaft, and 12/8 sash are generic.
lon: -73.10686595
lat: 43.86502228333333
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000674
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Open two-story
    recessed porch with four Doric columns per story, upper rail and pilastered centre entry fix the stage-3
    solid-slab discrepancy; still held because identity is reassigned 95.3m from the point, ell dormers
    are crude, the massive central chimney is an oversize dark shaft, and 12/8 sash are generic.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: weak match reassessed; L footprint merges main and ell
sculpt: sculpt.py
anchor:
  lon: -73.10686595
  lat: 43.86502228333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d542c9e4d44652c0b2ae1b00bbee4540d9243fe2d74652c047544db5bbee45409dc4d622d84652c06ceee87fb9ee4540eba9d557d74652c048461850b9ee454032e36da5d74652c09dda19a6b6ee454016bc8d72d54652c0c19c8f21b6ee4540d542c9e4d44652c0b2ae1b00bbee4540
  bbox:
  - -73.1069419
  - 43.8649332
  - -73.106744
  - 43.8651034
publishable: false
---

# 84000674 — Stagecoach Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Stagecoach Inn Leicester: 2.5-story wood 5x2-bay main block 38ft10, simultaneous ell north, carriage barn c.1900 separate; moved Jan 1977 (Sec.7).
- South facade original two-story recessed porch, four unfluted Doric columns each story, centre entry with pilasters/entablature, pedimented gables.
- Clapboard, composition gable roofs, 12/8 sash surviving, ell 1.5-story five-by-two bays with dormers and massive central chimney.

## Match decision

reassigned: nearest 9932d63c 59m2 too small (barn/shed); chosen f5559488 L-plan 212.8m2 95m = main+ell. Chosen f5559488-c816-444c-adea-27791afc96a2 score 0.0, dist 95.3m,
area 212.8m2, Overture height 5.2, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.10686595, 43.86502228333333), never the NRHP point [-73.10751396999996, 43.86584809800007].
Footprint problem: weak match reassessed; L footprint merges main and ell.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 5.2m ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: reassigned (score 0.0, dist 95.3m, L-plan main+ell).
Largest discrepancy: Identity reassigned 95.3m from point; signature two-story recessed porch is a solid slab block with no four Doric columns per story, ell dormers and massive central chimney are weak, 12/8 sash generic.

Stage-5 changes, addressing that discrepancy first: Solid porch slab removed so the two-story recessed porch reads open, with four enlarged Doric columns per story with capitals, upper rail, and centre entry with pilasters/entablature on the recessed back wall; pedimented gable triangles, massive central chimney, and 12/8 sash bars added. Identity reassigned at 95.3 m as flagged.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
