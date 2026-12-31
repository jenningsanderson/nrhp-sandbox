---
nrhp_ref: '06001116'
name: Willard Manufacturing Company Building
state: vermont
county: Franklin
city: St. Albans
address: 25 Stowell St.
gers_id: 71688ec7-8b41-4229-bf3d-7bd488dd21eb
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Fix lands: dense
  south bay rhythm, aluminium siding palette, limestone foundation, additions distinguished. Remaining:
  documented c.200x65ft block compressed into L footprint, south rhythm over-dense X windows, additions
  render cream, end faces blank, rafter-tail cornice unreadable. Photos placeholder, Section 7 only. No
  regression.'
lon: -73.08612905555555
lat: 44.81059981111111
eave_height_m: 7.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001116
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Fix lands: dense
    south bay rhythm, aluminium siding palette, limestone foundation, additions distinguished. Remaining:
    documented c.200x65ft block compressed into L footprint, south rhythm over-dense X windows, additions
    render cream, end faces blank, rafter-tail cornice unreadable. Photos placeholder, Section 7 only.
    No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2.5
footprint_problem: 'merged/undersize: documented c.200x65ft block plus additions compressed into L footprint;
  long block + east addition modelled'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.08612905555555
  lat: 44.81059981111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000068fa360e864552c0452e3883bf67464068565b56864552c0abff18dfbc674640652431f77f4552c0116f9d7fbb6746404828c7ae7e4552c0d5592db0c7674640b8c3cb78804552c023afbd05c86746406f360cd5834552c0f57e4864c46746403ab01c21834552c0cc33e5f9c26746406357a4d3844552c0a38c5d47c16746405148d7f1844552c04500265fbf67464068fa360e864552c0452e3883bf674640
  bbox:
  - -73.0863243
  - 44.8104095
  - -73.0858571
  - 44.8107917
publishable: false
---

# 06001116 — Willard Manufacturing Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.40); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1896 large flat-roofed two-story timber industrial building, limestone foundation, novelty siding under aluminium (Section 7).
- Large 3/6/3 and 3/9 sash with transoms, rafter-tail cornice; east entrances/loading door, south elevation 34 bays.
- West corrugated/garage addition and north steel addition; Photos PDF placeholder, Text photo log only.

## Match decision

confident: point-in footprint. Chosen 71688ec7-8b41-4229-bf3d-7bd488dd21eb score 90.0, dist 0.0m,
area 934.9m2, Overture height 9.5, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.08612905555555, 44.81059981111111), never the NRHP point [-73.08595639299995, 44.81050981100003].
Footprint problem: merged/undersize: documented c.200x65ft block plus additions compressed into L footprint; long block + east addition modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/flat 8.0m; Overture height 9.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Documented c.200x65ft block is compressed into an L footprint; south elevation's 34 bays collapse to a short run of X windows with blank faces elsewhere, west/north additions merge into one lower block, and novelty/aluminium siding, limestone foundation and rafter-tail cornice are unreadable beige. Photos placeholder, judged on Section 7.

Fix applied: dense south bay rhythm, additions distinguished, limestone foundation, rafter-tail cornice, loading door and east entrances, aluminium siding. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
