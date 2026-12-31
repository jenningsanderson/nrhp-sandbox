---
nrhp_ref: '03001166'
name: Union Co-operative Store Bakery
state: vermont
county: Washington
city: Barre
address: 46 1/2 Granite St.
gers_id: 8a70d909-33d9-4837-84f3-e39a88c4a674
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick palette, bracketed
  shed canopy, splayed-arch sash and parapeted flat-roof addition now read; garage door no longer overlaps
  windows. Canopy brackets and gable vent remain small, boarded-window character and canted rear corner
  are weak.
lon: -72.50659221818182
lat: 44.19851553636364
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001166
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick palette,
    bracketed shed canopy, splayed-arch sash and parapeted flat-roof addition now read; garage door no
    longer overlaps windows. Canopy brackets and gable vent remain small, boarded-window character and
    canted rear corner are weak.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: 'none major: footprint L-plan matches main block + flat-roof addition'
sculpt: sculpt.py
anchor:
  lon: -72.50659221818182
  lat: 44.19851553636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000e83812c3692052c0f41a16fe67194640761e70b86a2052c089a6a2676919464005dcf3fc692052c05864856c6a1946404c570b476b2052c08d710f536c19464010c358f06c2052c08259fc016a1946409eab521f6d2052c0c4769c476a194640bcef73d76d2052c0dc76eb466919464069acfd9d6d2052c024e131f268194640579d30bc6d2052c0127640c8681946408d74ab8c6b2052c0d292228d65194640e777f5856b2052c07f94c78965194640e83812c3692052c0f41a16fe67194640
  bbox:
  - -72.5067042
  - 44.1984112
  - -72.5064552
  - 44.1986183
publishable: false
---

# 03001166 — Union Co-operative Store Bakery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1913 1.5-story 3x3-bay gable-front brick bakery, c.38x48ft overall, asphalt roof, concrete foundation, shed canopy on ornate wooden brackets across front (Section 7).
- Flat-roof 2x3-bay brick side addition (1916-25) with canted rear corner; splayed-arch lintels; boarded single-pane/double-hung windows; small square louvered vent in front gable.
- Southwest side later 10x10ft overhead garage door flanked by elevated windows. Photos viewed.

## Match decision

confident (nearest footprint 3.3m; adjacent named Socialist Labor Party Hall footprint rejected). Chosen 8a70d909-33d9-4837-84f3-e39a88c4a674 score 36.7, dist 3.3m,
area 239.3m2, Overture height 5.5, name None,
evidence ['dist 3.3m']. Anchor = footprint ring vertex-mean
(-72.50659221818182, 44.19851553636364), never the NRHP point [-72.50664986599998, 44.198588578000056].
Footprint problem: none major: footprint L-plan matches main block + flat-roof addition.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 7.0m from 1.5 stories + photos; Overture height 5.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.6 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2, footprint fit 3.5). Largest discrepancy: Flat-roof side addition is given a steep gable roof rivalling the main block, front canopy hangs on full-height posts instead of ornate brackets, garage door overlaps windows, and X-braced openings replace splayed-arch sash. Walls render beige, not brick; gable vent is present but tiny.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Replaced the canopy's full-height posts with ornate brackets under a shed canopy, gave the flat-roof side addition a parapet band so it no longer reads as a rival gable, switched sash to splayed-arch openings, cleared the garage door of the overlapping window, enlarged the gable vent, and deepened the brick palette with dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
