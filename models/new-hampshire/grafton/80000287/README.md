---
nrhp_ref: 80000287
name: Lisbon Inn
state: new-hampshire
county: grafton
city: Lisbon
address: Main St.
gers_id: 755c33f6-8904-4e42-b20e-1293434522f4
overture_version: 2
status: finished
held_reason: null
lon: -71.9120064
lat: 44.2133335
eave_height_m: 10.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000287
sculpt: sculpt.py
anchor:
  lon: -71.9120064
  lat: 44.2133335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000082397afc5efa51c090ab47d04e1b46409f7aff7a60fa51c0615bf56f4d1b4640ff2c4c955efa51c0a5b84f33491b464061ff756e5afa51c0f69095044d1b4640f484ca645dfa51c011ee844d531b4640bd37860060fa51c0ad2e4c4b511b464082397afc5efa51c090ab47d04e1b4640
  bbox:
  - -71.9121387
  - 44.2131714
  - -71.9117695
  - 44.2134797
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000287 — Lisbon Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1901 Queen Anne white clapboard L-plan symmetrical facade, 2 rectangular front corner towers 3 stories pyramidal caps with kicks above flat roof, tower 2/2 sash + plate glass 1st, between towers 5 bays 1st central double door, 8 bays 2nd (door to porch), 7 bays 3rd 4 attic vents, louvered blinds, brick basement story rear (ground descends to river), E elevation 8 bays, Colonial Revival porch system: 1st porch full facade 10 columns pedimented over tower windows, 2nd porch 4 columns flat roof, turned balustrades, oval sign. Photo confirms steep tower caps, 2-tier porch.

## Match decision

REJECTED top 711269cc (9.3m, 110m2, 2-story scale - too small for 3-story inn). Chosen 755c33f6 14.6m 543m2 h12.66 L-outline 24m facade; published coords 44.213194,-71.911917 sit on this footprint (40 S Main St).
Chosen GERS `755c33f6-8904-4e42-b20e-1293434522f4` v2, score 25.4, dist 14.6 m,
area 543.5 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
Identity: confident reassigned (size/height/coords converge; top rejected).
Anchor = footprint ring vertex-mean (-71.9120064, 44.2133335), never the NRHP point
(-71.91229633499995, 44.21323607700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 32°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 10.5 m / total 15.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000287 Lisbon Inn
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Minor: oval sign is a plain box and porch pediments over tower windows are missing.
footprintProblem: none
L-plan three-story inn, two front corner towers with pyramidal caps and flat roof match photo.
Five/eight/seven-bay front rhythm, tower sash and two-tier porch with ten/four columns are well counted.
White clapboard, louvered blinds implied by dark sash, and sign block are appropriate.
Reassigned footprint converges on size/height/published coords; porch extends as documented.
