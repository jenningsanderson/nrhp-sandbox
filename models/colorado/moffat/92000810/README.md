---
nrhp_ref: 92000810
name: State Armory
state: colorado
county: moffat
city: Craig
address: 590 Yampa Ave.
gers_id: 7a748469-76d5-43d8-8c84-9c8e70440617
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.54760283333333
lat: 40.51571066666667
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000810.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000810.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000810
sculpt: sculpt.py
anchor:
  lon: -107.54760283333333
  lat: 40.51571066666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000467bbc900ee35ac0b2bedc820042444090fa46cf08e35ac0b290ca5e00424440d8c0b1c208e35ac0577bd80b05424440a0ccf56c0ce35ac009b07e2205424440b209d5720ce35ac022122add024244409f7e068a0ee35ac0700b96ea02424440467bbc900ee35ac0b2bedc8200424440
  bbox:
  - -107.547764
  - 40.5156363
  - -107.5474097
  - 40.5157817
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000810 — State Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Two-story rectangular light/tan brick Mediterranean armory east front Yampa, symmetrical three-bay front recessed central bay triangular parapet cornice corbelled dark-brick arches STATE ARMORY terra cotta (lettering not modelled), central second three round-arch 9/9 windows, paired pilasters recessed double-door entrance sidelights/transoms steps, side bays stucco tower remnants paired flat-arch 9/9 second 9/1 first dark labels/lugsills stringcourse, north/south pilaster divisions flat-arch windows, bowstring truss roof rear, brick chimney SW. Photo 1 interior only viewed.

## Match decision

Chosen GERS `7a748469-76d5-43d8-8c84-9c8e70440617` v4, score 90.0, dist 0.0 m,
area 389 m², sources Microsoft ML Buildings. score90 point-in dist0 margin56.8; footprint 29.7x15.8m. Museum candidate north rejected point-in.
Anchor = footprint ring vertex-mean (-107.54760283333333, 40.51571066666667), never the NRHP point
(-107.54757855599996, 40.515731749000054).

## Model / stages / palette / heights

1 two-story brick block front east short end, stepped roof rear; 2 central round-arch trio+door, paired side windows, side windows; 3 triangular parapet approx box, stringcourse, stucco tower caps, chimney, steps. Palette tan/dark brick.

Heights eave 7.4 m / total 8.6 m: Eave 7.4/total 8.6m two-story armory, parapet 9.3m; Overture 4.76m rejected.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 92000810 State Armory (moffat, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2.5/3.5/4 = 3.10
Verdict: HELD
Largest discrepancy: Photo p1 interior only; vs text, central round-arch trio/door present but triangular parapet is a garbled box, side pilaster/window rhythm sparse, bowstring roof is a flat slab.
footprintProblem: none

Footprint point-in good. Tan/dark brick palette plausible.
