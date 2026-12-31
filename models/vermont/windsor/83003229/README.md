---
nrhp_ref: '83003229'
name: Aiken Stand Complex
state: vermont
county: Windsor
city: Barnard
address: E of Bernard off VT 12
gers_id: 672804a9-76b8-446b-8b68-525c341858bc
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Tavern rebuilt
  to documented 30x24ft five-by-two-bay plan with paired gable windows and pilastered entrance, auxiliary
  cottage built beside it, no regression; still held: sash/doors render rust-brown and oversized, foundation
  is a red band, identity remains name-reassigned/assumptive.'
lon: -72.59067242500001
lat: 43.73301435
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003229
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Tavern rebuilt
    to documented 30x24ft five-by-two-bay plan with paired gable windows and pilastered entrance, auxiliary
    cottage built beside it, no regression; still held: sash/doors render rust-brown and oversized, foundation
    is a red band, identity remains name-reassigned/assumptive.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: assumptive-flagged; footprint 11x10.6m larger than documented tavern 9.1x7.3m, auxiliary
  not modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.59067242500001
  lat: 43.73301435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9918f82cc2552c0e6adba0ed5dd4540c61dcaabce2552c0ecb2a904d5dd45401f2114a5ce2552c0c4115ac5d1dd454068356e7bcc2552c0be0c6bcfd1dd4540d9918f82cc2552c0e6adba0ed5dd4540
  bbox:
  - -72.5907392
  - 43.7329642
  - -72.5906056
  - 43.7330645
publishable: false
---

# 83003229 — Aiken Stand Complex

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

- Aiken Stand: c.1805 stagecoach tavern, 2.5-story Federal clapboard, central chimney, five-bay facade, 30x24ft five-by-two-bay plan (Section 7).
- c.1835 1.5-story five-bay Cape/Classic Cottage auxiliary, asbestos shingles; small outbuildings non-contributing.
- Sheet-metal gable roof, rubble stone foundation, paired gable windows. Photos viewed.

## Match decision

weak reassigned by exact name: 672804a9 'Aiken Stand Complex' 53m; nearer 317m2 footprint is barn/auxiliary cluster, rejected as principal. Chosen 672804a9-76b8-446b-8b68-525c341858bc score 25.0, dist 53.0m,
area 117.1m2, Overture height 6.2, name 'Aiken Stand Complex',
evidence ["name-sim 1.00 'Aiken Stand Complex'"]. Anchor = footprint ring vertex-mean
(-72.59067242500001, 43.73301435), never the NRHP point [-72.59020966599996, 43.73258442400004].
Footprint problem: assumptive-flagged; footprint 11x10.6m larger than documented tavern 9.1x7.3m, auxiliary not modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.2m; Overture height 6.2m under-read.
4. Judge gate (stage 3, HELD mean 2.7/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Tavern rebuilt to its documented 30x24 ft five-by-two-bay Federal plan (9.1x7.3 m, central chimney, paired gable windows, pilastered entrance with fanlight, rubble foundation) and the c.1835 1.5-story five-bay auxiliary cottage built beside it in light trim with its own gable roof and chimney, instead of one near-square block.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
