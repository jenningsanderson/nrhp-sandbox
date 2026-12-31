---
nrhp_ref: 01000259
name: St. Ann's Episcopal Church
state: vermont
county: Franklin
city: Richford
address: Jct. of Church and Town Sts.
gers_id: 5d302b10-0477-4c81-9503-d5da1836be5e
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: bellcast
  hip with six-sided steeple on NE tower, tripartite front window cluster, fieldstone foundation band,
  sacristy. Remaining: side casements read two not three per side, front tripartite is an X cluster, footprint
  undersize vs documented overall dimensions. No regression.'
lon: -72.6718386
lat: 44.9977583
eave_height_m: 4.4
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000259
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: bellcast
    hip with six-sided steeple on NE tower, tripartite front window cluster, fieldstone foundation band,
    sacristy. Remaining: side casements read two not three per side, front tripartite is an X cluster,
    footprint undersize vs documented overall dimensions. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: 'undersize/simplified: footprint narrower/shorter than documented 30x70ft overall;
  tower/sacristy at edges'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.6718386
  lat: 44.9977583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000543541d4fd2a52c0a83ae466b87f464042db2049ff2a52c0f475cf70b97f46400b6366fa002b52c05c959fafb47f46401ebd8685ff2a52c00f5ab4a5b37f4640543541d4fd2a52c0a83ae466b87f4640
  bbox:
  - -72.6719347
  - 44.9976699
  - -72.6717425
  - 44.9978467
publishable: false
---

# 01000259 — St. Ann's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.40); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1883 vernacular Queen Anne clapboard church, 1 story + basement, steep slate gable, fieldstone foundation (Section 7).
- Chapel documented 20x70ft, peak 22ft, tripartite stained-glass front window, casements three per side.
- NE 7x7ft bell tower/narthex with bellcast hip and six-sided steeple; SE sacristy; photos confirm corner steeple.

## Match decision

confident: point-in footprint. Chosen 5d302b10-0477-4c81-9503-d5da1836be5e score 90.0, dist 0.0m,
area 141.7m2, Overture height 7.065950393676758, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.6718386, 44.9977583), never the NRHP point [-72.67176175999998, 44.997800537000046].
Footprint problem: undersize/simplified: footprint narrower/shorter than documented 30x70ft overall; tower/sacristy at edges.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.4m/steeple 11.5m; documented peak 22ft=6.7m, Overture 7.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Tripartite stained-glass front window is absent and three casements per side become sparse oversize X openings; NE bell tower's bellcast hip and six-sided steeple are a plain pyramid, fieldstone foundation/sacristy are unreadable, and the footprint is undersize vs documented 30x70ft overall.

Fix applied: tripartite stained-glass front window, three casements per side, bellcast hip + six-sided steeple, fieldstone foundation, sacristy. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
