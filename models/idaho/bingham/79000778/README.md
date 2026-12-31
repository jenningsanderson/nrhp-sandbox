---
nrhp_ref: '79000778'
name: St. Paul's Episcopal Church
state: idaho
county: bingham
city: Blackfoot
address: 72 N. Shilling Ave.
gers_id: 093a64ff-23de-4add-9811-59f657773a3e
overture_version: 4
status: finished
held_reason: null
lon: -112.34203
lat: 43.187953667
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000778.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000778.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000778
sculpt: sculpt.py
anchor:
  lon: -112.34203
  lat: 43.187953667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004337fb03e5155cc03f70952710984540b5de6fb4e3155cc06a6b44300e98454073d53c47e4155cc041d829560d984540f7cdfdd5e3155cc0fa2b64ae0c98454074232c2ae2155cc034f6251b0f9845407f83f6eae3155cc050a73cba119845404337fb03e5155cc03f70952710984540
  bbox:
  - -112.342103
  - 43.187887
  - -112.341929
  - 43.188041
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000778 — St. Paul's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

St Paul's Episcopal Church: small frame Gothic Revival, nave approx 18x30ft, all openings pointed arch (main NW entrance in gabled enclosed porch, nave windows, side entrance in small western extension, belfry orifices, convex-triangle window above porch), carpenter-Gothic scrollwork and upright/pendant finials in porch/nave gables, stepped enclosed steeple on ridge near NW end with battered base, belfry and spire (spire, not statue). Photo from northwest: white church, porch double doors, tall steeple with cross, pointed nave windows. Modelled at documented nave scale; footprint 107.1m2 includes porch/extension.

## Match decision

Nearest candidate 10.6m, area 107.1m2, at Shilling/Pacific corner per description; score 29.4, assumptive nearest <=25m with matching road. Rejected larger 256-276m2 neighbours south.
Match confidence: medium-high assumptive. Chosen GERS 093a64ff-23de-4add-9811-59f657773a3e v4, score 29.4, dist 10.6m, area 107.1m2, evidence ['dist 10.6m'].
Anchor = footprint ring vertex-mean (-112.342030000, 43.187953667), never the NRHP point [-112.34215150799997, 43.188092726000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.5x9.1 m model on footprint axes (u at 134.5°, centre offset 1.0,-0.6 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 6.4 m from nomination form, documented dimensions and photo proportion.
Wall [0.92, 0.9, 0.84, 1], roof [0.36, 0.34, 0.33, 1], accent [0.92, 0.9, 0.84, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Judge reviews

# Judge review — 79000778 St. Paul's Episcopal Church

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Pointed-arch nave windows render as X/diamond shapes and walls are beige rather than white; otherwise nave, porch and spire read correctly
footprintProblem: none

Small Gothic Revival nave, gabled enclosed porch, side extension and stepped steeple with spire (correctly a spire, not a statue) match photo/Section 7. Carpenter-Gothic scrollwork/finials simplified. Footprint includes porch/extension at documented nave scale.
