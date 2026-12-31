---
nrhp_ref: '100007221'
name: Perley Block
state: vermont
county: Franklin
city: Enosburg Falls
address: 366 Main St.
gers_id: 35be9d59-3c57-4339-95b6-b7a545adb4c0
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: brick
  palette, banded pilasters and blind arches over second-story sash groups, Modernist banded ground floor
  with display glass. Remaining: merged L rear mass oversize, side elevations blank, recessed entries
  unreadable. Substitute text only. No regression.'
lon: -72.8044315625
lat: 44.9076635875
eave_height_m: 10.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007221
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: brick
    palette, banded pilasters and blind arches over second-story sash groups, Modernist banded ground
    floor with display glass. Remaining: merged L rear mass oversize, side elevations blank, recessed
    entries unreadable. Substitute text only. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: merged L footprint likely includes rear/adjacent volumes; main block + rear mass modelled
materials_note: 'Substitute: Wikipedia description citing draft nomination; NPS PDFs placeholders.'
sculpt: sculpt.py
anchor:
  lon: -72.8044315625
  lat: 44.9076635875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004209336d7f3352c092d90f6734744640a6553e15813352c000d6f4ea2d7446400ea320787c3352c03d844c8d2b74464044a275f97b3352c0420d3a7c2d744640807b43867a3352c0ddeba4be2c7446403870bd5c7a3352c0a71a62612d744640da56b3ce783352c060408a952c744640bdb66dce773352c08ecc237f307446404209336d7f3352c092d90f6734744640
  bbox:
  - -72.8047536
  - 44.9075791
  - -72.8041874
  - 44.9078492
publishable: false
---

# 100007221 — Perley Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.20); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Substitute Wikipedia/nomination summary: 1908 Renaissance Revival commercial block, 2.5-story masonry/steel frame, brick exterior.
- Second story sash groups between banded pilasters under rounded blind arches; c.1960 Modernist ground floor with banded aluminium siding and display windows.
- Two recessed commercial entries; NPS Text/Photos placeholders.

## Match decision

confident: point-in footprint at 366 Main St. Chosen 35be9d59-3c57-4339-95b6-b7a545adb4c0 score 90.0, dist 0.0m,
area 787.7m2, Overture height 11.0, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.8044315625, 44.9076635875), never the NRHP point [-72.80461099999997, 44.907714000000055].
Footprint problem: merged L footprint likely includes rear/adjacent volumes; main block + rear mass modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.2m/flat 10.7m; Overture height 11.0m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Second-story sash groups between banded pilasters under rounded blind arches are sparse X slits on a blank beige block; c.1960 Modernist ground floor with banded aluminium siding/display windows and recessed entries is absent, brick renders beige, and the merged L rear mass is oversize. Substitute text only.

Fix applied: banded pilasters and blind arches over second-story sash groups, Modernist banded-aluminium ground floor with display glass and recessed entries. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
