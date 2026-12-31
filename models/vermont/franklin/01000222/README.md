---
nrhp_ref: '01000222'
name: Enosburg Congregational Memorial Church
state: vermont
county: Franklin
city: Enosburg
address: TH No. 2,
gers_id: 5be46672-02a9-42f9-a1af-73da97d71f1a
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: white
  clapboard, tall wood-shingle spire over full octagonal louvered level, round-arch entry, stained-glass
  sides. Remaining/regression: chimney STILL floats detached above the roof in az45/135/315, rear tower
  unreadable, side windows small X openings. Floating chimney not fixed.'
lon: -72.753670075
lat: 44.882807675
eave_height_m: 6.2
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000222
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: white
    clapboard, tall wood-shingle spire over full octagonal louvered level, round-arch entry, stained-glass
    sides. Remaining/regression: chimney STILL floats detached above the roof in az45/135/315, rear tower
    unreadable, side windows small X openings. Floating chimney not fixed.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: 'none material: rectangle is church body; tower/porch modelled at front edge'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.753670075
  lat: 44.882807675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000572c34c63d3052c0d8721d99fd7046409b86f24f3a3052c06c8e18e2fd7046403590d37c3a3052c058b55a160271464028d6a9f23d3052c02fda88cc01714640572c34c63d3052c0d8721d99fd704640
  bbox:
  - -72.753781
  - 44.8827392
  - -72.7535591
  - 44.8828762
publishable: false
---

# 01000222 — Enosburg Congregational Memorial Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.80); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Italianate church built 1820/rebuilt 1870, white clapboard rectangle 3x3 bays, standing-seam metal roof, sanctuary above meeting room (Section 7).
- Centred square front tower half-detached from pediment, octagonal louvered level and tall wood-shingle spire.
- Round-arch entrance, stained-glass side windows, rear narrow tower; photos confirm white church and central spire.

## Match decision

confident: point-in exact-name footprint. Chosen 5be46672-02a9-42f9-a1af-73da97d71f1a score 115.0, dist 0.0m,
area 238.7m2, Overture height 5.612422943115234, name 'Enosburg Congregational Memorial Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Enosburg Congregational Memorial Church'"]. Anchor = footprint ring vertex-mean
(-72.753670075, 44.882807675), never the NRHP point [-72.75364548999994, 44.882775898000034].
Footprint problem: none material: rectangle is church body; tower/porch modelled at front edge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 10.2m/spire 16.5m; Overture height 5.6m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): White clapboard renders beige and the tall wood-shingle spire is shortened to a cone over a compressed octagonal level; round-arch entry and stained-glass side windows are small X openings, rear tower is unreadable, and the chimney floats above the roof in some views.

Fix applied: tall wood-shingle spire over full octagonal louvered level, round-arch entry, stained-glass sides, rear tower capped, white clapboard. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
