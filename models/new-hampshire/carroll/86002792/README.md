---
nrhp_ref: 86002792
name: Jewell, Bradbury, House
state: new-hampshire
county: carroll
city: Sandwich
address: Ferncroft Rd.
gers_id: 136708d1-381b-4165-86f6-b8fce8c15501
overture_version: 1
status: finished
lon: -71.3610279
lat: 43.9119853
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002792.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002792.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002792
sculpt: sculpt.py
anchor:
  lon: -71.3610279
  lat: 43.9119853
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000f4b5ef81cd751c095dd27a2baf445401776622019d751c01e7fb3deb9f44540b2f50ce118d751c0ed365e70bcf44540ecd6d75f1bd751c0b73709efbcf445406954e0641bd751c0abd106bbbcf44540f1a77cbe1cd751c0582fd0ffbcf445400f4b5ef81cd751c095dd27a2baf44540
  bbox:
  - -71.3611432
  - 43.9119223
  - -71.3608935
  - 43.9120178
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002792 — Jewell, Bradbury, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1802-3 1.5-story wood-frame house about 30x40ft, white clapboard front/ends, shingled rear, tall square brick center chimney, asphalt gable roof; 5-bay south front, 9/6 windows, central door 4-light transom; east gable wing (orig shed) wood-shingled, brick chimney, irregular fenestration, shed porch at west door; barn west not modelled. Photo 1 viewed (SW).

## Match decision

Chosen 136708d1 score30 polygon-overlap1.00 dist179m from parcel point, 162.1m2, 19.0x8.7m E-W rectangle = house+ east wing inside NR polygon; assumptive identity_held (point is parcel-scale, no name/address in footprint). SE cluster candidates rejected: outside house/wing form, small sheds/other farm buildings.
Chosen GERS `136708d1-381b-4165-86f6-b8fce8c15501` v1, score 30.0, dist 179.2 m,
area 162.1 m², sources OpenStreetMap. Identity: assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.3610279, 43.9119853), never the NRHP point
(-71.36134360814124, 43.910329346392714).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -7.8°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m. Eave 4.6m/ridge 7.4m from 1.5-story form + Photo 1 proportion; wing lower.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, judge HELD 3.20): wood-shingled east wing differentiated from the white clapboard front/ends (wing walls/end and the shingled rear elevations of house and wing in muted shingle material). Shed porch at the wing west door rebuilt with sloped shed roof, deck, posts and rail. Regression/detail: 5-bay south front kept regular; wing fenestration kept irregular as documented but at uniform sash size. Identity remains polygon-overlap assumptive, flagged.

6. Stage-6 fix (re-judge HELD 3.40, largest discrepancy: shingled wing/rear rendered near-black): shingle/roof tone lightened 0.35->0.52/0.47/0.40 weathered wood-shingle (asphalt roof weathered grey-brown at same tone); horizontal shingle coursing shadow-lines added on wing front/rear/end and shingled main rear to differentiate walls from roof plane. White clapboard front/ends, 5-bay rhythm, irregular wing fenestration unchanged; identity polygon-overlap assumptive remains flagged.

## Judge reviews

# Judge review — 86002792 Jewell, Bradbury, House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Differentiate wood-shingled east wing/rear from white clapboard front
footprintProblem: unsure-match
30x40ft 1.5-story house, 5-bay south front, tall center chimney and east wing match photo.
Wing/rear shingle material not distinguished; shed porch minimal.
Polygon-overlap identity inside parcel accepted, no name/address confirmation.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Shingled wing/rear rendered near-black; lighten to weathered wood shingle
footprintProblem: unsure-match
East wing and rear elevations differentiated in shingle material from white clapboard front, and wing shed porch rebuilt with roof, deck, posts and rail.
5-bay south front regular, wing fenestration irregular as documented at uniform sash size; identity polygon-overlap assumptive. Improvement +0.20 over prior 3.20, below pass bar.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity remains polygon-overlap assumptive with no name/address confirmation; shingle walls and roof share one tone, separated only by coursing lines
footprintProblem: unsure-match
Shingle tone lightened to weathered wood (0.52/0.47/0.40) with regular coursing shadow-lines on wing/rear, clearly distinct from white clapboard front in render; materials 3->4.
No regression vs stage 3: 5-bay front and documented irregular wing fenestration at uniform sash size unchanged, coursing is evidence-based. Improvement +0.20 over stage-5 mean 3.40, now above pass bar.
