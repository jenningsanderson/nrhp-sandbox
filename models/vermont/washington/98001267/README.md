---
nrhp_ref: '98001267'
name: Socialist Labor Party Hall
state: vermont
county: Washington
city: Barre City
address: 46 Granite St.
gers_id: 6832a0f8-72c5-4ca6-a3eb-3e615bdc9861
status: finished
held_reason: null
lon: -72.50679235
lat: 44.198819825
eave_height_m: 8.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001267
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: gambrel roof approximated; footprint exact rectangle
sculpt: sculpt.py
anchor:
  lon: -72.50679235
  lat: 44.198819825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000007d7378b722052c0ca840431751946403f13ab506e2052c0da6443ed6d1946406fb724076c2052c04f47b6a970194640387bb141702052c0d5264eee7719464007d7378b722052c0ca84043175194640
  bbox:
  - -72.5069912
  - 44.1986672
  - -72.5065935
  - 44.1989725
publishable: true
---

# 98001267 — Socialist Labor Party Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 3.3, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Socialist Labor Party Hall 1900: 2.5-story red brick structure 50x108ft rectangular, running bond, exposed half-story brick basement, granite foundation, granite front stairs/sills/carved medallion, corbeled brick cornice/fanlight (Section 7).
- Two sections: two-story flat-roofed front portion 50x25ft, seven bays, centre entrance up eight granite steps, double-leaf five-panel door with segmental fanlight; single-story gambrel-roofed rear hall projection, asphalt shingles.
- Wide molded wood cornice; concrete loading dock southwest later. Gambrel approximated as steep gable, flagged.

## Match decision

confident (point-in-footprint + polygon + named, score 145). Chosen 6832a0f8-72c5-4ca6-a3eb-3e615bdc9861 score 145.0, dist 0.0m,
area 466.6m2, Overture height 8.2, name 'Socialist Labor Party Hall',
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00', "name-sim 1.00 'Socialist Labor Party Hall'"]. Anchor = footprint ring vertex-mean
(-72.50679235, 44.198819825), never the NRHP point [-72.50673759703746, 44.19868475079521].
Footprint problem: gambrel roof approximated; footprint exact rectangle.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Front eave 8.8m flat, rear hall ridge 8.6m; Overture height 8.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Rear hall roof rebuilt as a true gambrel (steep lower / shallow upper slopes) instead of a steep gable/hip; corbeled cornice with brackets, carved medallion disc, segmental fanlight over the double-leaf door and the eight-step granite entrance stair added; seven-bay front regularised. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 354111, sha256 3fc451eb71db03927a2bd2f775303446b2e1fa402d547adce90b3958fd8bda39.
