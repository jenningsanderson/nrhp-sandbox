---
nrhp_ref: '73000200'
name: Old West Church
state: vermont
county: Washington
city: Calais
address: 0.8 mi. S of Kent's Corner
gers_id: db943af6-0811-410f-ba77-f95d64f38393
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Tall three-tier
  steeple with octagonal third tier and weathervane, white clapboards and regular five-bay two-tier side
  windows now read against the photo. Oval panels render dark rather than green, entrances are small,
  and church partition inside the merged footprint at 66.7m remains assumptive.
lon: -72.4931826625
lat: 44.3581769125
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000200
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Tall three-tier
    steeple with octagonal third tier and weathervane, white clapboards and regular five-bay two-tier
    side windows now read against the photo. Oval panels render dark rather than green, entrances are
    small, and church partition inside the merged footprint at 66.7m remains assumptive.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 2.5
footprint_problem: merged footprint, church partition inferred; weak/no score evidence, flagged for judge
sculpt: sculpt.py
anchor:
  lon: -72.4931826625
  lat: 44.3581769125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000009fb7612911f52c0deaa9097da2d4640f02202c4931f52c0ef1582c1da2d4640ba9976d6931f52c05c48765bd82d464028d53e1d8f1f52c0326da411d82d464075ceaa2a8f1f52c069ce554ed62d46408ea3833f8d1f52c07bdd2230d62d4640f3b0ab248d1f52c0795be9b5d92d4640bc181417911f52c0eafc25f3d92d464009fb7612911f52c0deaa9097da2d4640
  bbox:
  - -72.4933983
  - 44.358099
  - -72.4929897
  - 44.3582384
publishable: false
---

# 73000200 — Old West Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1823-25 Old West Church, rectangular plan, white clapboards, gable end to road, three-tier steeple at front gable, third tier octagonal with green oval panels, gilded weathervane (nomination description).
- Three symmetrical main entrances with pilasters and shallow cornice into one-story vestibule; two tiers of small-paned clear windows light meeting room/galleries.
- Photo viewed: 5-bay side, tall steeple, neighbouring house to east inside merged footprint not modelled.

## Match decision

reassigned-assumptive: db943af6 L-footprint 66.7m from NRHP point is church + neighbouring house merged; church sub-block modelled at west portion; 27m2 and 171m2 candidates rejected as too small/long-thin. Chosen db943af6-0811-410f-ba77-f95d64f38393 score 0.0, dist 66.7m,
area 277.5m2, Overture height None, name None,
evidence []. Anchor = footprint ring vertex-mean
(-72.4931826625, 44.3581769125), never the NRHP point [-72.49303821899997, 44.35881789900003].
Footprint problem: merged footprint, church partition inferred; weak/no score evidence, flagged for judge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.4m, steeple to 16.8m from photo proportions; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.6 (massing/roof 3, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5). Largest discrepancy: Steeple is squat and boxy instead of the tall three-tier steeple with octagonal third tier, green oval panels and gilded weathervane in the photo; three symmetrical entrances overlap as X shapes, and five-bay two-tier side windows are sparse and irregular. Beige replaces white clapboards; church partition inside merged footprint at 66.7m is assumptive.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Rebuilt the squat boxy steeple as a tall three-tier steeple: arched-light first tier with cornice, octagonal third tier with dark oval panels, tall spire and weathervane; enlarged the three symmetrical entrances with pilasters and a shallow vestibule cornice, widened the regular five-bay two-tier side windows, and removed the undocumented chimney. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
