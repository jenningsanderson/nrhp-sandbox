---
nrhp_ref: 82004992
name: Jaffrey Mills
state: new-hampshire
county: cheshire
city: Jaffrey
address: 41 Main St.
gers_id: d385e221-d198-4023-a051-60600112bb0b
overture_version: 2
status: finished
held_reason: null
lon: -72.02288391249999
lat: 42.81519385
eave_height_m: 10.8
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004992
sculpt: sculpt.py
anchor:
  lon: -72.02288391249999
  lat: 42.81519385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008ac168fb7c0152c0b36785d84f684540c758b78b7a0152c09740a5a54d684540c3312658770152c0ceb0074955684540c9c3e7f3760152c0ec394437566845405399bdc7740152c0196481655b684540d6917e56740152c04e5d9e735c684540a7583508730152c0340f60915f684540d6011077750152c0513640c4616845408ac168fb7c0152c0b36785d84f684540
  bbox:
  - -72.0232533
  - 42.8148696
  - -72.022646
  - 42.8154836
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 82004992 — Jaffrey Mills

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; confident (name-exact, point-in-footprint); complex, matched main mill only. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7/inventory description read; Photos PDF viewed)

Section 7 + Photos viewed (aerial + Main St view): 1868 Original Building 106x50 ft brick, 4 stories incl. concave mansard with gabled 6/6 dormers, 12/12 segmental-arch windows in recessed bays, dentiled brick cornice, 18x18 ft NW stair/elevator tower (cupola removed pre-1940); 1897 four-story brick Addition NE, slightly pitched roof, same segmental-arch 12/12 windows, total length 235 ft. Mill Office, East Building across river, bridges/storage/loading dock are separate complex parts, not in matched footprint, not modelled.

## Match decision

Chosen d385e221 v2 score115 dist0 area996.8 name 'Jaffrey Mills' point-in-footprint; outline 71.1x14.2m = 235x50ft Original+1897 Addition exactly. REJECTED 97dbcacd 'Rivermill' 1193.8m2 overlapping/east complex footprint (East Building side), and town offices/pizza/library by name/distance. identity_held: complex - office/east/storage omitted.
Chosen GERS `d385e221-d198-4023-a051-60600112bb0b` v2, score 115.0, dist 0.0 m,
area 996.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.02288391249999, 42.81519385), never the NRHP point
(-72.02304142099996, 42.81513439200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 58.0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, chimneys, porch/steps/rails as
   documented; lettering not modelled.

Heights eave 10.8 m / total 16.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82004992 Jaffrey Mills
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Add end-wall windows and recessed-bay/panel detailing; long walls read too plain and tower is under-detailed.
footprintProblem: complex
1868 Original Building (106x50 ft, concave mansard, gabled dormers) plus 1897 four-storey slightly-pitched-roof addition give the documented 235 ft length and fill the named footprint exactly.
Nine segmental-arch bays per long side on each part with regular rhythm; six mansard dormers per slope.
Recessed arched bays, dentiled cornice (band only), tower recessed panels/hoist bays and end-wall windows are simplified or absent; cupola correctly omitted as removed.
Brick palette right; footprintProblem complex only because Mill Office/East Building/storage parts of the complex are outside the matched footprint and unmodelled.
