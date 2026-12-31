---
nrhp_ref: '91001615'
name: NAMCO Block
state: vermont
county: Windsor
city: Windsor
address: 1--17 Union St.
gers_id: 13a14723-ce08-4a87-a27e-1c11656c8874
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Four window rows,
  bow-front sash, full-height end porches, courtyard wings/partitions, concrete bands and central entrance
  added, no regression; still held: bows read as solid brick cylinders, end porches/courtyards barely
  legible at this scale, central entrance tiny.'
lon: -72.38925345
lat: 43.475598375000004
eave_height_m: 12.6
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001615.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001615.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001615
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Four window rows,
    bow-front sash, full-height end porches, courtyard wings/partitions, concrete bands and central entrance
    added, no regression; still held: bows read as solid brick cylinders, end porches/courtyards barely
    legible at this scale, central entrance tiny.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 2.5
  - 3.5
  - 3
footprint_problem: footprint simplifies bow fronts/courtyards; bows modelled as cylinders projecting,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.38925345
  lat: 43.475598375000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002f69311ddf1852c0b325ab22dcbc454090190346f21852c083e6cea7e9bc4540fa980f08f41852c04ab2b38de4bc4540347ff1b1e01852c03f912749d7bc45402f69311ddf1852c0b325ab22dcbc4540
  bbox:
  - -72.3898945
  - 43.47532
  - -72.3886178
  - 43.4758806
publishable: false
---

# 91001615 — NAMCO Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.7/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- NAMCO Block: four-story flat-roof brick structure bow fronts concrete detail, nine identical buildings symmetrical facade central entrance flanked bow fronts (Section 7).
- Wood-frame porches full height at end of each wing, courtyards between rear wings.
- Photos viewed; bay rhythm from nine-unit repetition.

## Match decision

confident (named, point-in-footprint, score 115); footprint 105x19m rectangle. Chosen 13a14723-ce08-4a87-a27e-1c11656c8874 score 115.0, dist 0.0m,
area 1978.6m2, Overture height 14.8, name 'NAMCO Block',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'NAMCO Block'"]. Anchor = footprint ring vertex-mean
(-72.38925345, 43.475598375000004), never the NRHP point [-72.38921209099993, 43.47561605200008].
Footprint problem: footprint simplifies bow fronts/courtyards; bows modelled as cylinders projecting, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 12.6m flat from 4 stories; Overture height 14.8m.
4. Judge gate (stage 3, HELD mean 2.7/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Four full window rows for the four stories (existing rows re-spaced, fourth row added front and rear), bow fronts given sash at every level, full-height wood porches with stacked decks and posts at both wing ends, rear courtyard wings fenestrated with courtyard partition walls, concrete floor bands and a central entrance pavilion with double doors, sign band and steps.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
