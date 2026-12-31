---
nrhp_ref: 01000218
name: St. George's Catholic Church
state: vermont
county: Franklin
city: Bakersfield
address: VT 25
gers_id: de66fee1-6d5d-45db-b2ae-53b3e5a9630a
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: two-stage
  white belfry with bellcast roof and cross, dark-red brick, tall side windows, rear hipped addition as
  own lower mass. Remaining: rear addition renders cream/blank rather than brick, side count reads about
  four not five, stained-glass tracery absent. No regression.'
lon: -72.800127625
lat: 44.781663
eave_height_m: 6.4
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000218
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: two-stage
    white belfry with bellcast roof and cross, dark-red brick, tall side windows, rear hipped addition
    as own lower mass. Remaining: rear addition renders cream/blank rather than brick, side count reads
    about four not five, stained-glass tracery absent. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 3
footprint_problem: 'merged rectangle: rear addition modelled as lower west block inside footprint'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -72.800127625
  lat: 44.781663
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009e9ed21c343352c01965ec3a0a6446407a83d492333352c051db8651106446406d116278363352c02d1911d610644640c6ccf401373352c0f5a276bf0a6446409e9ed21c343352c01965ec3a0a644640
  bbox:
  - -72.8002324
  - 44.7815622
  - -72.8000228
  - 44.7817638
publishable: false
---

# 01000218 — St. George's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.50); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Rectangular 3x5-bay gable-front common-bond brick church, 2.5 stories, c.1840 Greek Revival remodelled Gothic Revival, standing-seam roof (Section 7).
- Wooden two-stage belfry with bellcast metal roof/cross; tall pointed-arch stained-glass side windows; rear 1.5-story hipped addition.
- Photo shows dark red church, white belfry, tall side windows and rear addition.

## Match decision

confident: footprint 0.8m from NRHP point, plan matches church + rear addition. Chosen de66fee1-6d5d-45db-b2ae-53b3e5a9630a score 39.2, dist 0.8m,
area 293.4m2, Overture height 10.1, name 'Bakersfield Historical Society',
evidence ['dist 0.8m']. Anchor = footprint ring vertex-mean
(-72.800127625, 44.781663), never the NRHP point [-72.80003973699996, 44.781595423000056].
Footprint problem: merged rectangle: rear addition modelled as lower west block inside footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 10.1m/belfry 14.5m; Overture height 10.1m matches ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Two-stage white belfry with bellcast roof and cross is a plain pyramid cap; dark-red brick renders beige, five tall side windows reduce to about three X slits per face, and the rear hipped addition is merged invisibly into the rectangle.

Fix applied: two-stage white belfry with bellcast roof and cross, rear hipped addition as its own lower mass, five tall side windows, dark-red brick. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
