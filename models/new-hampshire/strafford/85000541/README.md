---
nrhp_ref: 85000541
name: Public Market
state: new-hampshire
county: strafford
city: Dover
address: 93 Washington St.
gers_id: 409a2066-c27d-46a7-9279-e69fffb7dff3
overture_version: 1
status: finished
held_reason: null
lon: -70.874848
lat: 43.19524326
eave_height_m: 13.2
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000541
sculpt: sculpt.py
anchor:
  lon: -70.874848
  lat: 43.19524326
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000006cfea902ffb751c0a7727f9aff9845406c2cbc26ffb751c0a12b11a8fe98454036e84b6fffb751c03162fab9fc984540bb062230fbb751c0268c6665fb984540f11c80c3fab751c09c9ceb45fe9845406cfea902ffb751c0a7727f9aff984540
  bbox:
  - -70.8749655
  - 43.195172
  - -70.8746804
  - 43.1953004
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000541 — Public Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

Morrill Block/Public Market: 4.5-story brick, steeply pitched gable roof parallel Washington St (facade SSE), west side extended north by lower 4.5-story gable ell, east side attached row; 4 tall chimneys front/rear slopes against side walls twin-corbelled tops; granite lintels/corner piers, brick dentil friezes double on facade; facade 4 bays above first story, west side 6 bays, ell 3 bays; 1927 storefront central splayed entry plate glass copper-framed, tin/copper shed over granite lintel; 6/1 sash.

## Match decision

REJECTED top ddebc0f7 Washington Street Mills 6122m2 211m (named mills). Chosen 409a2066 dist15m area212m2 9.9m front x21.5m deep, floors=4 matching 4.5-story block; assumptive (<=25m, Washington St row). da96659a 300m2 floors4 adjacent row building rejected as neighbour.
Anchor = footprint ring vertex-mean (-70.874848, 43.19524326), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

Heights eave 13.2 m / total 16.8 m from nomination dimensions/form and
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85000541 Public Market
Judge agent: separate judge
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Fifth chimney is added and 1927 splayed storefront/copper shed are simplified; remove extra stack and model storefront.
footprintProblem: unsure-match
4.5-storey brick block, steep gable parallel to street, lower ell and dentil friezes match evidence.
Four-bay facade above storefront and six-bay west side are regular.
Granite lintel bands and tall chimneys support Morrill Block reading.
Assumptive Washington St row match is plausible by floors/frontage, not name-proven.
