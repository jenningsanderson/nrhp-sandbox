---
nrhp_ref: '82001702'
name: Fletcher Union Church
state: vermont
county: Franklin
city: Fletcher
address: SR 1
gers_id: 01e0673a-3c31-4ad0-878e-308298f31896
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White meetinghouse
  body, projecting two-tier louvered belltower and wide eaves now read, fixing the stage-3 truncated cupola/house
  read; still held because tower cap is a grey pyramid rather than the photographed flat cap, side windows
  are over-tall distorted X-slashes rather than a regular 3-bay rhythm, and entrance detail is weak.
lon: -72.91183845
lat: 44.68257645
eave_height_m: 6.6
total_height_m: 14.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001702.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001702.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001702
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White meetinghouse
    body, projecting two-tier louvered belltower and wide eaves now read, fixing the stage-3 truncated
    cupola/house read; still held because tower cap is a grey pyramid rather than the photographed flat
    cap, side windows are over-tall distorted X-slashes rather than a regular 3-bay rhythm, and entrance
    detail is weak.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: point offset; rectangle excludes projecting tower depth, modelled at front edge
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.91183845
  lat: 44.68257645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2367cc15d3a52c0f4812e2b5e574640e3c6889f5a3a52c09b70afcc5b5746406dc7d45d593a52c01d435b295f5746403c37c87f5c3a52c07554da8761574640b2367cc15d3a52c0f4812e2b5e574640
  bbox:
  - -72.9119724
  - 44.682489
  - -72.9117045
  - 44.6826639
publishable: false
---

# 82001702 — Fletcher Union Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- Wood-frame meetinghouse, clapboard post-and-beam, rectangular 3x3 bays 56x38ft, bilateral symmetry (Section 7).
- Centred projecting two-tier belltower on gabled west facade housing entrance; steep sheet-metal gable, wide eaves/frieze.
- Large 6/6 sash, louvered belfry originally spire/weathervane, paired rear chimneys; photos confirm white church/tower.

## Match decision

confident by exact name Fletcher Union Church despite 30.7m point offset. Chosen 01e0673a-3c31-4ad0-878e-308298f31896 score 34.3, dist 30.7m,
area 221.7m2, Overture height 6.220581531524658, name 'Fletcher Union Church',
evidence ["name-sim 1.00 'Fletcher Union Church'"]. Anchor = footprint ring vertex-mean
(-72.91183845, 44.68257645), never the NRHP point [-72.91136706399993, 44.68245597300006].
Footprint problem: point offset; rectangle excludes projecting tower depth, modelled at front edge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 10.4m/tower 13.2m; Overture height 6.2m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.1 (massing/roof 2.0,
openings/bays 2.0, features 1.5, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Projecting two-tier belltower is truncated to a small cupola behind a hip-like roof; 3x3-bay meetinghouse reads as a two-story house with X windows, louvered belfry/entrance/wide eaves absent, chimneys sit on roof slope, walls tan vs white clapboard. Identity: confident by exact name Fletcher Union Church despite 30.7m point offset. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Projecting two-tier belltower built full-size on the gabled front housing the entrance, with arched tower window, louvered belfry on three faces, hipped cap and weathervane finial, replacing the truncated cupola behind the roof; meetinghouse sides have tall 6/6 sash in three bays (single tall level, not a two-story house rhythm), wide eaves with frieze band; paired rear chimneys seated into the rear slope; walls render white clapboard with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
