---
nrhp_ref: 15000670
name: Rollinsford Grade School
state: new-hampshire
county: strafford
city: Rollinsford
address: 487 Locust St.
gers_id: 6edec7a0-5ec9-45fe-a2d1-8e1a99e362f2
overture_version: 2
status: finished
held_reason: null
lon: -70.82397618333333
lat: 43.231869083333336
eave_height_m: 7.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000670
sculpt: sculpt.py
anchor:
  lon: -70.82397618333333
  lat: 43.231869083333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000086be0523c0b451c0bb97a02bb69d4540c071be7dc2b451c0f15476b0b49d4540cd0b0b49c1b451c0461dc29db09d454032bd0ee6c0b451c04c7ed5dbb09d45405dfdd824bfb451c04ff2d9f0aa9d45402860e05ebeb451c0f073d76dab9d4540b149230bbdb451c02e701ef3a69d4540942243d8bab451c0863f1e55a89d454041f6d5b0bab451c01542bdcfa79d45401ffe501fb7b451c0eaa2320faa9d4540afd2dd75b6b451c0694018d3a79d454093c83ec8b2b451c0df985423aa9d454032416898b5b451c0279c82a1b39d454000a8870dbbb451c070123933b09d4540e87f5e5dbab451c03c7b78e0ad9d4540537534b3bbb451c0d126e208ad9d45400aeeac82bdb451c045590927b39d45408c5363f8beb451c07bce273cb29d454086be0523c0b451c0bb97a02bb69d4540
  bbox:
  - -70.8243708
  - 43.2316574
  - -70.823412
  - 43.2321219
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000670 — Rollinsford Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1936 Colonial Revival, T-shaped two-story gabled brick school facing east, symmetrical windows (12/12), classical center entrance with fluted pilasters/entablature/arch, square cupola with copper domed roof + weathervane, north/south gable-end entrances with pedimented surrounds, two-story gabled gymnasium/auditorium extending west from rear (4 large 9/9 windows each side, tall square chimney at valley), 1965 one-story flat-roof annex extending north beyond main block with window bands, 1998 one-story kindergarten further north. Photos in Text PDF viewed (1937 front/rear); Photos PDF not digitized.

## Match decision

Top candidate score 115.0, dist 0.0 m, name-sim 1.00 'Rollinsford Grade School', area 1899.5 m2; footprint decomposes as main block east (u17..37,v-30..5), gym west, annex north, kindergarten NW - entrance/gym centerlines align at v=-12.2. Confident.
Chosen GERS `6edec7a0-5ec9-45fe-a2d1-8e1a99e362f2` v2, score 115.0, dist 0.0 m,
area 1899.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-70.82397618333333, 43.231869083333336), never the NRHP point
(-70.82361699999996, 43.23190000000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 23.2°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 13.2 m. Main eave 7.6/ridge 10.8 two stories; gym eave 8.0/ridge 11.0; annex/kindergarten 3.8/3.6 flat; total 13.2 cupola.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 15000670 Rollinsford Grade School
Judge agent: separate judge
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Cupola roof is a pyramid, not copper dome, and weathervane exceeds stated total; round dome and fix total height.
footprintProblem: none
T-plan decomposition into main block, gym, 1965 annex and kindergarten fits footprint and evidence.
Symmetrical east windows, centre entrance, gable-end doors, four large gym windows per side and annex bands are convincing.
Brick palette, cornice, portico columns and gym chimney are documented features.
Minor silhouette simplification at cupola only; no window-regularity regression.
