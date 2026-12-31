---
nrhp_ref: '05001422'
name: National Clothespin Factory
state: vermont
county: Washington
city: Montpelier
address: One Granite St.
gers_id: ed041d31-d7d1-4032-9db5-8724899ea4c0
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Grey clapboard corrected,
  regular industrial sash fills both long facades, north/west additions and second east entrance distinguished,
  elevator tower windowed. Additions still merge into one factory mass and sash detail is uniform dark
  slots; photos placeholder, judged on Section 7.
lon: -72.57075400000001
lat: 44.25228625
eave_height_m: 9.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001422
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Grey clapboard
    corrected, regular industrial sash fills both long facades, north/west additions and second east entrance
    distinguished, elevator tower windowed. Additions still merge into one factory mass and sash detail
    is uniform dark slots; photos placeholder, judged on Section 7.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
footprint_problem: footprint merges main block and additions; modelled as one 3-story mass with elevator
  tower, addition heights simplified
sculpt: sculpt.py
anchor:
  lon: -72.57075400000001
  lat: 44.25228625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a36b706c872452c0c73a0b314d204640f4cdeca98b2452c02eb6ffb748204640fbaa01ef892452c018247d5a45204640ec12d55b832452c050ae84494c20464021f5e857842452c06d7940344e204640df2a99ad862452c039b46dbd4b204640a36b706c872452c0c73a0b314d204640
  bbox:
  - -72.5710244
  - 44.2521165
  - -72.5705175
  - 44.2523866
publishable: false
---

# 05001422 — National Clothespin Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- c.1918 three-story 2x12-bay wood-frame factory, flat overhanging roof, grey clapboard, granite foundation, elevator shaft past roofline at east corner (Section 7).
- Two-story shed addition north facade; one-story c.1925 addition west facade raised to three stories at southwest end; associated 1-story office/storage by river not modelled.
- East primary facade two entrances, regular industrial sash. Photos PDF placeholder; text only.

## Match decision

confident (point-in-footprint, score 90). Chosen ed041d31-d7d1-4032-9db5-8724899ea4c0 score 90.0, dist 0.0m,
area 477.9m2, Overture height None, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.57075400000001, 44.25228625), never the NRHP point [-72.57071930099994, 44.25228448200005].
Footprint problem: footprint merges main block and additions; modelled as one 3-story mass with elevator tower, addition heights simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.6m flat roof from 3 stories; elevator shaft to 12.6m; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.7 (massing/roof 3, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 3). Largest discrepancy: Three-story flat-roof factory and elevator tower read, but north shed and west additions are indistinguishable in one merged mass, half the long facade is blank instead of regular 2x12-bay industrial sash, only one of two east entrances is legible, and grey clapboard renders beige. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Distinguished the two-story north shed addition and the west addition (own roof slab and vertical division) from the main three-story mass, widened the regular 2x12-bay industrial sash so no long facade is blank, added the second east entrance with steps and elevator-tower windows, and corrected the grey clapboard palette with dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
