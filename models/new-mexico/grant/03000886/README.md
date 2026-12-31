---
nrhp_ref: 03000886
name: Silver City Woman's Club
state: new-mexico
county: grant
city: Silver City
address: 411 Silver Heights Blvd.
gers_id: 5f0912a7-2bc1-4278-9a97-7c2b85b589ac
overture_version: 5
status: finished
held_reason: null
lon: -108.27152865
lat: 32.78294385
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000886.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000886.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000886
sculpt: sculpt.py
anchor:
  lon: -108.27152865
  lat: 32.78294385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000da0242eb61115bc089320a383a64404038c0273163115bc0835b2d663a644040567a127d63115bc0565f025c356440403f9aa03c62115bc044f4103235644040e07a5e3b62115bc08511b17735644040e16c29d65f115bc080828b15356440401c12adcb5f115bc00e7ff21c36644040b73533445f115bc0d2c26515366440401d5a643b5f115bc0fccb4983366440404766e4e25e115bc0d24c9c81366440401db924bd5e115bc037dec25f386440402f69311d5f115bc04216b36f38644040a0ae49125f115bc0e3c5c2103964404075de10f461115bc0dd4a0a8739644040da0242eb61115bc089320a383a644040
  bbox:
  - -108.2716973
  - 32.78287
  - -108.2714074
  - 32.7830322
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000886 — Silver City Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 one-story Pueblo Revival, white stucco adobe, flat roof curvilinear/stepped parapet, decorative bell tower over main entry + SW corner detail, vigas over three front window groupings and entry, grouped 6/6 double-hung, double three-panel entry + two double glass doors with five-light transoms on front, L plan hall 43x69ft, patio wall east. Photos 1-2 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `5f0912a7-2bc1-4278-9a97-7c2b85b589ac` v5, score 35.6, dist 29.4 m,
area 350.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name Silver City Woman's Club.
Exact Overture name match; nearest unnamed 18m rejected in favour of named footprint 29.4m from NRHP point.
Anchor = footprint ring vertex-mean (-108.27152865, 32.78294385), never the NRHP point
(-108.27159999999998, 32.78258000000005).
Footprint problem: none; L-plan approximated as main rectangle + entry/patio features.

## Model / stages / palette / heights

1. Massing: footprint-rooted 25×16 m main block on footprint axes
   (u at 180°, front at +v), roof flat, plus documented wings where present.
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 4.6 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Removed dark flat slab: recessed roof behind stucco stepped front parapet; full-height stepped-cap bell tower with larger bell arch; protruding viga ends over grouped 6/6 window pairs and entry; enlarged double glass doors with transoms.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

L plan carved (west hall + front east wing, open patio notch with enclosure wall and patio door); flat roof lightened and recessed per leg; side/rear openings differentiated with rear viga ends.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
