---
nrhp_ref: '05001234'
name: Worcester Town Hall
state: vermont
county: Washington
city: Worcester
address: 12 Worcester Village Rd.
gers_id: 0177b5f7-b5d8-4551-9af0-1db3a4dd3ece
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Full-width hipped
  porch on posts with balustrade, triangular vent, cornice returns and sign board added; white clapboard/grey
  roof correct. Paired windows still render as dark X-mullion slots, rear addition is plain, and the assumptive
  score-12.1 match caps footprint fit.
lon: -72.549527225
lat: 44.3755835
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001234.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001234.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001234
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Full-width hipped
    porch on posts with balustrade, triangular vent, cornice returns and sign board added; white clapboard/grey
    roof correct. Paired windows still render as dark X-mullion slots, rear addition is plain, and the
    assumptive score-12.1 match caps footprint fit.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: assumptive match (score 12.1, no road/name evidence in extract); plan/distance converge,
  flagged for judge
sculpt: sculpt.py
anchor:
  lon: -72.549527225
  lat: 44.3755835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005a4f08782d2352c02578431a15304640e97c1ddd2d2352c0793a5794123046403ed23b70292352c0aaf23d23113046407a04920b292352c055302aa9133046405a4f08782d2352c02578431a15304640
  bbox:
  - -72.5496743
  - 44.375523
  - -72.5493802
  - 44.375644
publishable: false
---

# 05001234 — Worcester Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1912 2.5-story gable-front vernacular frame town hall, Queen Anne details, clapboard, grey standing-seam metal roof, concrete foundation (Section 7).
- Front (west): full-width hipped porch on four turned posts, centred double-leaf door, paired 1/1 windows 2nd floor, triangular louvered vent and oversized cornice returns in gable, sign board.
- North/south 4 bays paired windows both floors; one-story rear addition full width, shallow gable roof, brick chimney on north slope. Photos PDF is placeholder (not digitized); text only.

## Match decision

reassigned-assumptive: nearest footprint 0177b5f7 at 27.9m, 22x8.8m rectangle matching gable-front hall + rear addition; next candidate 49m2 rejected as too small. Chosen 0177b5f7-b5d8-4551-9af0-1db3a4dd3ece score 12.1, dist 27.9m,
area 193.5m2, Overture height 7.2, name None,
evidence []. Anchor = footprint ring vertex-mean
(-72.549527225, 44.3755835), never the NRHP point [-72.54946074399999, 44.37527492500004].
Footprint problem: assumptive match (score 12.1, no road/name evidence in extract); plan/distance converge, flagged for judge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.0m from 2.5 stories; Overture height 7.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.6 (massing/roof 3, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5). Largest discrepancy: Gable-front hall and rear addition read, but full-width hipped porch on turned posts becomes a flat slab on plain posts, paired 1/1 windows are dark bowtie shapes, and triangular vent, oversized cornice returns and sign board are absent. Rear addition roof is an oversized hip; identity is assumptive (score 12.1) so footprint fit cannot pass. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Rebuilt the porch as a full-width hipped roof on turned posts with bases, capitals, deck and balustrade, added the triangular louvered gable vent, oversized cornice returns and sign board, widened windows to the paired rhythm, and lowered the rear addition to its shallow gable. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
