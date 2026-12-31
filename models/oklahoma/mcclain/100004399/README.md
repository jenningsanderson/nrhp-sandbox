---
nrhp_ref: '100004399'
name: Harris Palace Store
state: oklahoma
county: mcclain
city: Byars
address: 214 E. Ripley St.
gers_id: 57be6cff-2426-4b3b-8a4f-5aa7f78668b7
overture_version: 2
status: finished
held_reason: null
lon: -97.05334785
lat: 34.87415275
eave_height_m: 5.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004399
sculpt: sculpt.py
anchor:
  lon: -97.05334785
  lat: 34.87415275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001e215e32694358c05fe2d92fe96f4140764c82dc6a4358c0dc5fe234e96f4140cf66d5e76a4358c0ff12a749df6f4140773bb13d694358c082959e44df6f41401e215e32694358c05fe2d92fe96f4140
  bbox:
  - -97.0534
  - 34.8740011
  - -97.0532957
  - 34.8743044
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004399 — Harris Palace Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1904 red-orange brick one-part commercial block (reduced from two stories 1913-25, depth expanded), 28 ft wide x 128 ft deep, ~18 ft parapeted north facade, flat asphalt roof, 3-bay storefront: recessed central entry with angled display windows and double doors flanked by wide display bays (now infilled with paired windows), corrugated-metal awning, board-and-batten clerestory band, ghost sign, dentilled brick cornice, corner pillars rising past parapet, west facade 4 bays with shallow-arched headers and stepping parapet. Section 7 + historic photos/maps in Text PDF viewed; Photos PDF not digitized (placeholder).

## Match decision

Chosen GERS `57be6cff-2426-4b3b-8a4f-5aa7f78668b7` v2, score 103.8, dist 0.0 m,
area 310.5 m², sources OpenStreetMap, Microsoft ML Buildings. Score 103.8 point-in-footprint, area 310.5 m2, 9.2x33.7 m vs nomination 28x128 ft (8.5x39.0 m, 331 m2); OSM name 'Fowlers General Store' is a later occupant. Margin 90.6 over next candidate. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.05334785, 34.87415275), never the NRHP point
(-97.05336499999999, 34.87414800000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.28×33.46 m frame on footprint axes (u at -0.42°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/cupola
   as documented; lettering not modelled.

Heights eave 5.5 m / total 5.9 m from nomination form, story
count and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — mcclain/100004399 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: model depth 33.7 m vs nomination 128 ft (39.0 m); storefront display bays are plain windows, angled recessed entry not modelled
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

One-part brick commercial block with 3-bay storefront, corrugated awning suggestion, clerestory/ghost-sign bands, dentil/cornice band, corner pillars past parapet, west 4 arched bays and stepping parapet all present. Red-orange brick palette correct. Regression/detail: bays regular; ghost-sign lettering correctly omitted, awning/clerestory silhouette present.
