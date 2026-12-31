---
nrhp_ref: '76000139'
name: St. John's Episcopal Churdh
state: vermont
county: Franklin
city: Highgate Falls
address: Highgate Falls Village Green
gers_id: 80354e9d-c0c7-436f-88c1-aa95aaa21c04
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick nave and a
  tiered steeple with octagonal belfry/conical stages now read against the photos, fixing the stage-3
  pyramid-on-box; still held because steeple stages are spiky/star-like, the Gothicized Palladian window
  and paired doors overlap as X clusters, side pointed-arch bays are sparse, and the vestry remains a
  simplified rear mass.
lon: -73.04810855
lat: 44.93023275
eave_height_m: 5.8
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000139
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Brick nave and
    a tiered steeple with octagonal belfry/conical stages now read against the photos, fixing the stage-3
    pyramid-on-box; still held because steeple stages are spiky/star-like, the Gothicized Palladian window
    and paired doors overlap as X clusters, side pointed-arch bays are sparse, and the vestry remains
    a simplified rear mass.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: simplified trapezoid footprint; vestry/lean-to at rear simplified
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.04810855
  lat: 44.93023275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000014ba0155124352c0da0649fa0f774640266daaee114352c0322c353113774640d7c05609164352c0d2ad32ae137746406000868a164352c039f5dc9d1077464014ba0155124352c0da0649fa0f774640
  bbox:
  - -73.0482508
  - 44.9301751
  - -73.0479695
  - 44.9302881
publishable: false
---

# 76000139 — St. John's Episcopal Churdh

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1831-33 brick Gothic/Federal church, high one story, common bond, ashlar limestone foundation, narrow central entrance pavilion (old-form Section 7).
- Gothicized Palladian window over paired doors/fanlight, pointed-arch side windows three bays, marble sills.
- Five-stage steeple: brick base, octagonal belfry, cross-gablets, conical roof, octagonal stage and spire; photos confirm.

## Match decision

defensible weak match: nearest footprint 17.2m, height 16.8m signals steeple. Chosen 80354e9d-c0c7-436f-88c1-aa95aaa21c04 score 22.8, dist 17.2m,
area 217.3m2, Overture height 16.8, name None,
evidence ['dist 17.2m']. Anchor = footprint ring vertex-mean
(-73.04810855, 44.93023275), never the NRHP point [-73.04832738899995, 44.93004968500003].
Footprint problem: simplified trapezoid footprint; vestry/lean-to at rear simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.8m/ridge 9.8m/spire 17.0m; Overture height 16.8m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.2 (massing/roof 2.5,
openings/bays 2.0, features 2.0, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Nave and spire silhouette read, but five-stage steeple (octagonal belfry/cross-gablets/conical stages) is a small pyramid on a box, Gothicized Palladian window/paired doors and three-bay pointed-arch sides sparse, vestry collapses to a triangle, walls tan vs brick. Identity: defensible weak match: nearest footprint 17.2m, height 16.8m signals steeple. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Five-stage steeple built in full: brick entrance-pavilion base with paired doors, fanlight and Gothicized Palladian window with narrow flanks; octagonal louvered belfry; cross-gablet stage with gablet triangles on three faces; conical stage; octagonal louvered stage; spire. Three-bay pointed-arch side windows enlarged with dark stained glazing, ashlar foundation band added, and the rear vestry is a walled volume with shed roof and Gothic windows instead of a collapsing triangle; walls render brick.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
