---
nrhp_ref: '15000582'
name: Jones-Pestle Farmstead
state: vermont
county: Washington
city: Waitsfield
address: 339 Bridge St.
gers_id: 2ae714a5-e3c3-4dd5-aa5a-c42c55510f4b
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Main Classic Cottage
  raised over lowered ell, three-bay front with Greek Revival entry and paired outer windows legible,
  white clapboard/dark foundation correct. Main roof renders as a warped oversized hip and ell partition
  is approximate; photos placeholder, judged on Section 7.
lon: -72.81971974285715
lat: 44.1860014
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000582
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Main Classic Cottage
    raised over lowered ell, three-bay front with Greek Revival entry and paired outer windows legible,
    white clapboard/dark foundation correct. Main roof renders as a warped oversized hip and ell partition
    is approximate; photos placeholder, judged on Section 7.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: footprint includes ell; main block/ell partition approximate
sculpt: sculpt.py
anchor:
  lon: -72.81971974285715
  lat: 44.1860014
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000dbb80f8a773452c02041f163cc17464011a4f732763452c05b0bb3d0ce17464059599187743452c0c1f00005cd174640c5e40d30733452c0c0fe356acf1746404ca59f70763452c053848a60d21746407033cb54773452c0e3e88596d0174640f29881ca783452c0f65fe7a6cd174640dbb80f8a773452c02041f163cc174640
  bbox:
  - -72.8198725
  - 44.185925
  - -72.8195305
  - 44.1861077
publishable: false
---

# 15000582 — Jones-Pestle Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- c.1840 1.5-story eaves-front 2x3-bay Classic Cottage farmhouse, main block 44x24ft, 16x16ft ell at rear northeast corner, fieldstone foundation, narrow clapboards, asphalt shingle roof (Section 7).
- Front southwest facade 3 bays, entry slightly off-centre with Greek Revival surround, paired windows in outer bays; narrow brick chimneys at ridge near each gable end; 1/1 sash replacing 12/8.
- Farmstead barns are separate footprints, not modelled. Photos PDF placeholder; text only.

## Match decision

confident (point-in-footprint + polygon overlap, score 120). Chosen 2ae714a5-e3c3-4dd5-aa5a-c42c55510f4b score 120.0, dist 0.0m,
area 260.8m2, Overture height 8.7, name None,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.81971974285715, 44.1860014), never the NRHP point [-72.8196921558118, 44.18600677246356].
Footprint problem: footprint includes ell; main block/ell partition approximate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.4m from 1.5 stories; Overture height 8.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.9 (massing/roof 3, openings/bays 2.5, features 2.5, materials/color 3, footprint fit 3.5). Largest discrepancy: Classic Cottage and ell read with brick ridge chimneys, but ell mass rivals/exceeds the 44x24ft main block, front three-bay facade with off-centre Greek Revival entry and paired outer windows is not legible, and windows are sparse red slots. Beige clapboard/asphalt roof plausible; fieldstone foundation is a brown strip. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Raised the Classic Cottage main block and lowered the ell so the ell no longer rivals the 44x24ft main block, made the three-bay front legible with a Greek Revival entry surround, paired outer windows on both floors, dark glass instead of red slots, and a fieldstone-dark foundation band. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
