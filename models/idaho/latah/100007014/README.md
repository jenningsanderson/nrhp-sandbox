---
nrhp_ref: '100007014'
name: Mountain Home Grange Hall
state: idaho
county: latah
city: Potlatch
address: 1044 Mountain Home Rd.
gers_id: 5d6eef94-baf0-448a-98a4-02eaeb710cf5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9388613
lat: 47.00706388333333
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007014
sculpt: sculpt.py
anchor:
  lon: -116.9388613
  lat: 47.00706388333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009caedd2c143c5dc08841aa72eb804740f4328ae5163c5dc030d406cce8804740b91ad995163c5dc060a05a33e880474052a51c82193c5dc0254c625ae5804740d6726726183c5dc0b09701c2e2804740e5637781123c5dc0d7187442e88047409caedd2c143c5dc08841aa72eb804740
  bbox:
  - -116.9390569
  - 47.0069201
  - -116.9386295
  - 47.0071853
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007014 — Mountain Home Grange Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1935 main hall + 1936 front anteroom + 1953 rear addition, single-story wood frame 20x65ft, three front-gabled sections, standing-seam metal roofs, open eaves/exposed rafter tails/knee braces, narrow lap siding front/sides, shiplap rear, one-over-one double-hung windows, SW facade to Mountain Home Rd, brick chimney SE of middle section, CMU chimney rear. Photos 3-12 exterior: weathered white siding, steep gables, sparse side windows.

## Match decision

Point-in-footprint score90 but 384m2 irregular polygon vs documented 121m2 hall; 6.1x19.8m building inset along NE-SW axis, footprint too-big/wrong-shape. Chosen 5d6eef94-baf0-448a-98a4-02eaeb710cf5 v4, score 90.0, dist 0.0 m,
area 383.9 m2. Anchor = footprint ring vertex-mean (-116.9388613, 47.00706388333333),
never the NRHP point (-116.93890797099999, 47.00700789200005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 45 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 3.3 m / total 6.6 m from nomination form, documented
dimensions and photo proportion. Wall [0.86, 0.84, 0.8, 1], roof [0.58, 0.62, 0.64, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: 384m2 irregular outline vs documented 20x65ft/121m2 hall inset; three sections barely stepped, knee braces/rafter tails absent, side windows over-regular
footprintProblem: too-big
