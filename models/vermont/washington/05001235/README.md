---
nrhp_ref: '05001235'
name: Worcester Village School
state: vermont
county: Washington
city: Worcester
address: 17 Calais Rd.
gers_id: a4f54d86-ee1d-41d4-a722-8d891e5d053f
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Gable-front porch,
  double entry, flared shingle band and paired side windows now present, chimney reduced. Spindle valence,
  mixed clapboard/shingle/beaded siding and round-headed attic windows are barely legible; size-based
  assumptive match caps footprint fit.
lon: -72.5481599
lat: 44.372494149999994
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001235
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Gable-front porch,
    double entry, flared shingle band and paired side windows now present, chimney reduced. Spindle valence,
    mixed clapboard/shingle/beaded siding and round-headed attic windows are barely legible; size-based
    assumptive match caps footprint fit.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2.5
footprint_problem: weak score (20.8) but size/plan convergence; flagged assumptive
sculpt: sculpt.py
anchor:
  lon: -72.5481599
  lat: 44.372494149999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000024d1cb28162352c0411e0b1baf2f46407d193158162352c0adda3521ad2f46401fecb9f1132352c04815c5abac2f4640c6a354c2132352c0dc589aa5ae2f464024d1cb28162352c0411e0b1baf2f4640
  bbox:
  - -72.5482388
  - 44.372457
  - -72.548081
  - 44.3725313
publishable: false
---

# 05001235 — Worcester Village School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1892 2.5-story gable-front frame Queen Anne school, 20x35ft, two classrooms (one per floor), double entry, front porch with spindle valence (Section 7).
- Mixed siding: clapboards, wood shingles, beaded boards; flared shingle band between stories; round-headed attic windows; decorative rafter tails; corbelled brick chimney.
- Bank of paired windows on west side (1926-41 light-law change); paired 1/1 windows elsewhere. Photos PDF placeholder; text only.

## Match decision

reassigned by documented size: a4f54d86 (79.7m2, 11.8x6.8m) matches 20x35ft plan at 19.2m; larger 346m2 candidate rejected as merged/neighbour. Chosen a4f54d86-ee1d-41d4-a722-8d891e5d053f score 20.8, dist 19.2m,
area 79.7m2, Overture height 3.8409786224365234, name None,
evidence ['dist 19.2m']. Anchor = footprint ring vertex-mean
(-72.5481599, 44.372494149999994), never the NRHP point [-72.54803734499995, 44.37268763900005].
Footprint problem: weak score (20.8) but size/plan convergence; flagged assumptive.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.6m from 2.5 stories; Overture height 3.8m is ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.6 (massing/roof 3, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5). Largest discrepancy: Porch runs along the long eave side rather than the gable front with spindle valence, double entry is not legible, mixed clapboard/shingle/beaded siding and flared shingle band collapse to uniform beige with a thin trim strip, and round-headed attic windows are square dark slots under an oversized black chimney. Assumptive size-based match. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Made the gable-front porch legible with a hipped roof, spindle valence and balustrade, enlarged the double entry with shared steps, added the flared shingle band between stories and a foundation band to break up the uniform siding, changed attic windows to round-headed arches, paired the side windows, and reduced the oversized chimney. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
