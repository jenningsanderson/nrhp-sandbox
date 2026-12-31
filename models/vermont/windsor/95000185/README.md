---
nrhp_ref: '95000185'
name: Beaver Meadow Union Chapel
state: vermont
county: Windsor
city: Norwich
address: N side VT 132
gers_id: 0f10865c-c73a-4370-86f6-d7bb2dfdd6b7
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Rear wing, open
  truncated bell tower with louvers/spire, east chimney with Latin-cross pattern, tall side windows and
  double-door entrance added, no regression; still held: sash/doors render rust-brown in grouped slabs,
  tower louvers dark, chimney cross oversized.'
lon: -72.37384551666666
lat: 43.764432633333335
eave_height_m: 4.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000185
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Rear wing, open
    truncated bell tower with louvers/spire, east chimney with Latin-cross pattern, tall side windows
    and double-door entrance added, no regression; still held: sash/doors render rust-brown in grouped
    slabs, tower louvers dark, chimney cross oversized.'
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
footprint_problem: footprint step modelled as single block; tower at ridge front, flagged
sculpt: sculpt.py
anchor:
  lon: -72.37384551666666
  lat: 43.764432633333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c2679027ee1752c08c14cac2d7e1454081da5ec1ec1752c08decef11d6e14540ed20c033eb1752c0b5d5f6c0d8e145402d944c4eed1752c048d1144bdbe145409ea8b6e5ed1752c0e4535b45dae145406922c731ed1752c04f80176cd9e14540c2679027ee1752c08c14cac2d7e14540
  bbox:
  - -72.3739108
  - 43.7643454
  - -72.3737306
  - 43.7645048
publishable: false
---

# 95000185 — Beaver Meadow Union Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.5/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1915 1.5-story frame chapel, gable-end orientation, steeply pitched roof, truncated bell tower, free of stylistic trim (Section 7).
- Short open bell tower straddles ridge above entry; brick chimney east elevation Latin-cross brick pattern.
- No lancet windows/pilasters/portico. Photos viewed.

## Match decision

confident (named, 8.3m, score 56.7). Chosen 0f10865c-c73a-4370-86f6-d7bb2dfdd6b7 score 56.7, dist 8.3m,
area 126.7m2, Overture height 8.9, name 'Beaver Meadow Union Chapel',
evidence ['dist 8.3m', "name-sim 1.00 'Beaver Meadow Union Chapel'"]. Anchor = footprint ring vertex-mean
(-72.37384551666666, 43.764432633333335), never the NRHP point [-72.37363633299998, 43.764456890000076].
Footprint problem: footprint step modelled as single block; tower at ridge front, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 8.0m, tower 11.0m; Overture height 8.9m.
4. Judge gate (stage 3, HELD mean 2.5/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Rear wing built, solid bell-tower box replaced by an open truncated tower (corner posts, louver slats, pyramid cap and spire) straddling the ridge above the entry, floating chimney replaced by an east-elevation brick stack with trim Latin-cross pattern, tall side windows densified and the gable-end entrance given double doors, steps and a disc in the gable.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
