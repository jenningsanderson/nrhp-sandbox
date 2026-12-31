---
nrhp_ref: 09000294
name: Snow, Arthur, House
state: idaho
county: latah
city: Moscow
address: 2949 Clyde Rd.
gers_id: 10ae35ca-6485-48cf-84c9-abd550425470
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.01141960000001
lat: 46.6927802
eave_height_m: 3.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000294
sculpt: sculpt.py
anchor:
  lon: -117.01141960000001
  lat: 46.6927802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d595cff2bc405dc06d95bb2aab5847400b50093ebc405dc05b446f4caa58474072aebc3fb9405dc08fbb52e0ae5847403cf482f4b9405dc0a00c9fbeaf584740d595cff2bc405dc06d95bb2aab584740
  bbox:
  - -117.0115325
  - 46.6926971
  - -117.0113067
  - 46.6928633
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000294 — Snow, Arthur, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

c.1918 one-and-one-half-story Bungalow/Craftsman, side-gabled, red brick veneer first level, yellow lapped siding upper, dark trim, east facade full-width porch under extended roof on four square piers on brick pedestals, brick porch skirt/wing walls, door north of center, nine-over-one + six-over-one windows north, ribbon of four four-over-one south, prominent front-gabled dormer with four nine-light casements, exposed rafter tails/braces, brick chimney north eaves, enclosed west porch, small rear dormer. Two-car brick garage NW (separate, not in footprint). Photos 1-7.

## Match decision

No complete house footprint: nearest candidates are fragments (21m2 and this 92m2 diagonal fragment 29m W). House modelled at documented/photo scale centred on the fragment cluster; footprint too-small/wrong-shape, position approximate. Rejected 304m2 block 221m SW as neighbouring/trailer-court fabric. Chosen 10ae35ca-6485-48cf-84c9-abd550425470 v4, score 11.4, dist 28.6 m,
area 91.7 m2. Anchor = footprint ring vertex-mean (-117.01141960000001, 46.6927802),
never the NRHP point (-117.01093723999998, 46.69287899700004).
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 3.7 m / total 7.4 m from nomination form, documented
dimensions and photo proportion. Wall [0.88, 0.72, 0.34, 1], roof [0.45, 0.2, 0.14, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: No complete footprint (92m2 diagonal fragment, 28.6m); house centred on fragment cluster so placement/scale unverified, front dormer reads shed-like not front-gabled
footprintProblem: too-small
