---
nrhp_ref: '97001162'
name: Stone Row, Old
state: vermont
county: Addison
city: Middlebury
address: Jct. of S. Main St. and Old Chapel Rd.
gers_id: e6562974-c443-4d86-a971-c0f341413c7c
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stone Row-length
  block cut to Old Chapel only inside the footprint, centred three-stage tower with arched openings, triangular
  front-step projection and gable oculi fix the stage-3 whole-row discrepancy; still held because a dormitory-like
  four-floor window grid remains, tower is generic stacked tiers, steps are tiny, and Starr/Painter Halls
  are excluded from the complex.
lon: -73.17602955
lat: 44.00909696666667
eave_height_m: 13.6
total_height_m: 27.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001162
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stone Row-length
    block cut to Old Chapel only inside the footprint, centred three-stage tower with arched openings,
    triangular front-step projection and gable oculi fix the stage-3 whole-row discrepancy; still held
    because a dormitory-like four-floor window grid remains, tower is generic stacked tiers, steps are
    tiny, and Starr/Painter Halls are excluded from the complex.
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
footprint_problem: 'complex: Old Chapel only; Starr/Painter Halls separate'
sculpt: sculpt.py
anchor:
  lon: -73.17602955
  lat: 44.00909696666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a665ff97464b52c0fcae63b72a01464000975bb5464b52c04bb43fab270146407980dd9f414b52c087e69546270146409dcc8987414b52c0322482cc29014640c118366f414b52c05adf76572c014640472fb484464b52c01fad20bc2c014640a665ff97464b52c0fcae63b72a014640
  bbox:
  - -73.1761907
  - 44.0090111
  - -73.1758688
  - 44.0091777
publishable: false
---

# 97001162 — Stone Row, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Old Stone Row Middlebury College: three limestone four-story gable-roofed buildings; Old Chapel 1835-36 centre, gable-front, triangular front-step projection, three-stage bell tower classical (Sec.7).
- Painter Hall 1812-16 and Starr Hall 1860-61 flank as dormitories, rectangular mill-like plans, slate roofs, Starr twin gabled wall dormers with oculi.
- Chosen named Old Chapel footprint modelled only; Starr/Painter separate named footprints not modelled.

## Match decision

confident by name (named Old Chapel, score 28.7 weak, 0.0m). Chosen e6562974-c443-4d86-a971-c0f341413c7c score 14.0, dist 26.0m,
area 428.6m2, Overture height 16.7, name 'Old Chapel',
evidence []. Anchor = footprint ring vertex-mean
(-73.17602955, 44.00909696666667), never the NRHP point [-73.17557322299996, 44.00893726100003].
Footprint problem: complex: Old Chapel only; Starr/Painter Halls separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 13.6m/ridge 17.2m/tower 27.5m; Overture height 26.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 2.5,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.0). Identity: confident by name (Old Chapel, score 14.0, 26.0m).
Largest discrepancy: Single 39.8m-long, 13.6m-eave block is the length of the whole Stone Row, not Old Chapel only, while Starr/Painter Halls are said to be excluded; three-stage tower is offset/generic, triangular front-step projection and dormitory bay rhythm/oculi are absent.

Stage-5 changes, addressing that discrepancy first: 39.8 m Stone Row-length block cut to Old Chapel only (17x13 m, inside the 429 m2 footprint); seven-bay dormitory rhythm replaced by chapel bays with tall arched windows; three-stage tower centred on the front with arched openings per stage; triangular front-step projection added; gable oculi added. Starr/Painter Halls remain excluded.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
