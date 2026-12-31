---
nrhp_ref: '78000229'
name: Methodist-Episcopal Church
state: vermont
county: Caledonia
city: Stannard
address: Off VT 16
gers_id: 6eabd950-0a65-4181-a577-eba8928c0886
status: finished
held_reason: null
lon: -72.21234465
lat: 44.5424241
eave_height_m: 4.8
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000229
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
footprint_problem: 'none: footprint 12.4x10.7m; engaged tower modelled at facade corner'
sculpt: sculpt.py
anchor:
  lon: -72.21234465
  lat: 44.5424241
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000060a46142960d52c0f6b9354470454640d0b29366980d52c002deb87b6f45464018c1b5c9970d52c08710fc146c454640bf2264c5950d52c05d77a9c76c45464060a46142960d52c0f6b9354470454640
  bbox:
  - -72.2124268
  - 44.5423609
  - -72.2122663
  - 44.5424886
publishable: true
---

# 78000229 — Methodist-Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story post-and-beam clapboard church (1888), granite foundation, double-leaf panelled door under blind pointed arch in steep gable projection, flanked by tall 4/4 lancet windows with pointed drip mouldings (nomination description).
- Three-tier engaged tower at east end of facade: two tiers with truncated pyramidal imbricated-shingle roofs, belfry tier with paired louver openings, steep pyramidal shingle roof, blind gable dormers, weathervane.
- Sides three bays 4/4 pointed-arch windows; rear blank; originally red body/green roof, repainted white; standing-seam metal roof. Photos show tower and lancets.

## Match decision

reassigned-confident: chosen named 'Stannard-Greensboro Bend Methodist Church' 6eabd950 (45.6m); nearer 'Stannard Town Office' candidate is the schoolhouse/town hall, rejected. Chosen 6eabd950-0a65-4181-a577-eba8928c0886 score 0.0, dist 45.6m,
area 124.5m2, Overture height 10.1, name 'Stannard-Greensboro Bend Methodist Church',
evidence []. Anchor = footprint ring vertex-mean
(-72.21234465, 44.5424241), never the NRHP point [-72.21294775799998, 44.542636422000044].
Footprint problem: none: footprint 12.4x10.7m; engaged tower modelled at facade corner.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.8m/ridge 8.6m, tower to 15.5m; Overture height 10.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.4 (massing/roof 3.5,
openings/bays 3.0, features 3.0, materials/color
3.5, footprint fit 4.0). Largest discrepancy:
Tower is two plain tiers with a pyramid cap, not the three-tier engaged tower with truncated pyramidal shingle roofs, paired louver belfry openings, blind gable dormers and weathervane; side windows are rectangular, not tall pointed-arch lancets with drip mouldings, the documented blank rear gets invented windows, and a chimney is added. Facade lancets/door and steep gable otherwise read correctly. Identity: reassigned-confident: chosen named 'Stannard-Greensboro Bend Methodist Church' 6eabd950 (45.6m); nearer 'Stannard Town Office' candidate is the schoolhouse/town hall, rejected. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Tower rebuilt in three tiers with truncated pyramidal shingle roofs between tiers, paired louver belfry openings on all faces, steep pyramidal roof with blind gable dormers and weathervane; side windows changed to tall pointed-arch lancets with drip mouldings; documented blank rear left blank (invented rear windows removed); invented chimney removed; blind pointed arch over the double-leaf door modelled; wall colour written as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
