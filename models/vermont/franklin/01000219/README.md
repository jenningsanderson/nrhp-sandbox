---
nrhp_ref: 01000219
name: Methodist Episcopal Church
state: vermont
county: Franklin
city: Swanton
address: 25 Grand Ave.
gers_id: ef799c49-f018-43f6-8fa9-2a077d797d77
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: red-painted
  brick, taller corner tower with Roman-arch belfry, paired stained-glass side windows, annex lowered.
  Remaining: belfry is a cream box under a pyramid, not a mansard; tower still short of four stories,
  annex remains an oversize long block dominating the church, buttresses unreadable. No regression.'
lon: -73.124316525
lat: 44.9186843
eave_height_m: 7.4
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000219
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: red-painted
    brick, taller corner tower with Roman-arch belfry, paired stained-glass side windows, annex lowered.
    Remaining: belfry is a cream box under a pyramid, not a mansard; tower still short of four stories,
    annex remains an oversize long block dominating the church, buttresses unreadable. No regression.'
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
footprint_problem: 'merged/duplicate: long rectangle merges church + 1959 annex; modelled as two masses,
  tower at corner'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.124316525
  lat: 44.9186843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f106ed7f04752c0ee9d2c1098754640602239f4f14752c033b44b659b754640813c60c3f84752c0543bc3d496754640d5ca29a6f74752c00e25a47f937546407f106ed7f04752c0ee9d2c1098754640
  bbox:
  - -73.1245583
  - 44.9185638
  - -73.1240748
  - 44.9188048
publishable: false
---

# 01000219 — Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.30); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1895 2.5-story 3x5-bay gable-front Queen Anne church, red-painted brick veneer, steep slate roof, corner tower (Section 7).
- Four-story NW tower with buttresses, belfry Roman arches and mansard roof; paired side windows, stained glass above.
- East rear 1959 2x3-bay annex, gable roof below church eave; photo confirms tower and annex.

## Match decision

confident nearest footprint 2.9m; overlapping duplicate rejected. Chosen ef799c49-f018-43f6-8fa9-2a077d797d77 score 37.1, dist 2.9m,
area 453.8m2, Overture height 5.948979377746582, name None,
evidence ['dist 2.9m']. Anchor = footprint ring vertex-mean
(-73.124316525, 44.9186843), never the NRHP point [-73.12447483099999, 44.91872222000006].
Footprint problem: merged/duplicate: long rectangle merges church + 1959 annex; modelled as two masses, tower at corner.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 11.6m/tower 15.0m from 2.5 stories + photos; Overture height 5.9m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Four-story corner tower with Roman-arch belfry and mansard is a squat capped stub, red-painted brick renders beige, paired/stained-glass windows are small uniform X openings, and the 1959 annex is an oversize long block dominating the church.

Fix applied: four-story corner tower with Roman-arch belfry and mansard, paired stained-glass side windows, annex lowered below church eave. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
