---
nrhp_ref: 86002273
name: US Post Office--Dover Main
state: new-hampshire
county: strafford
city: Dover
address: 133--137 Washington St.
gers_id: 21808096-495e-4c95-b321-a9d3a4ffc36f
overture_version: 2
status: finished
lon: -70.876914125
lat: 43.195092499999994
eave_height_m: 5.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002273
sculpt: sculpt.py
anchor:
  lon: -70.876914125
  lat: 43.195092499999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000073f0f1ae1fb851c01f36470cf1984540f2c7597d1ab851c0cb5fc6b9f29845407b7ab6581bb851c034d0c65bf8984540a56f2dee1ab851c00a7f2b7ef8984540336c94f51bb851c0715fbd40ff984540e91db81421b851c0d8721d99fd984540dd13da2821b851c01ff1d01cfe984540248c553923b851c08446b071fd9845406bc889c022b851c0f1924957fa9845402461df4e22b851c08680327cfa98454042661d4421b851c0d7ab23a2f39845401977de2120b851c0f47c1700f498454073f0f1ae1fb851c01f36470cf1984540
  bbox:
  - -70.8771499
  - 43.1948562
  - -70.8766168
  - 43.1952897
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: 09e7c0fa-a9ec-40b9-84c7-bf1cfb5ec4d7
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002273 — US Post Office--Dover Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911 one-story Beaux-Arts post office, beige/tan brick, limestone architrave cornice/quoins/banding, hipped standing-seam tin roof behind parapet; NE facade five bays, centre former entrance now arched 28/20 window flanked by arched 12/12 with sidelights, outer 12/12 with 8-pane transoms; NW Chestnut facade rectangular 12/12; 1963/1979 flat-roof tan-brick additions SW/SE with rectangular windows, loading/workroom/lobby. Photos 1 (NW+NE corner) and 3 (NE five-bay front, festoon/keystone, lettered frieze) viewed.

## Match decision

Chosen GERS `21808096-495e-4c95-b321-a9d3a4ffc36f` v2, score 52.3, dist 2.0 m,
area 1392.3 m², sources OpenStreetMap, Microsoft ML Buildings. confident: score 52.3, dist 2.0m, name 'Dover Post Office', class post_office, area 1392.3m2 incl additions; next candidate Dover Baptist Church 37.2m rejected by name/identity.
Anchor = footprint ring vertex-mean (-70.876914125, 43.195092499999994), never the NRHP point
(-70.87708530399993, 43.19503358700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 12.4°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, dormers, porch/steps, discs/turrets
   as documented; lettering not modelled.

Eave 5.6m/total 7.0m: one tall story + low hip behind parapet from photos; Overture height 5.67m corroborates eave. Gaps/inference are flagged in the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 86002273 US Post Office--Dover Main
Judge agent: separate judge
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Centre former entrance is modelled as door below arched window; make it arched window to sill and add quoins/parapet detail.
footprintProblem: none
Beaux-Arts tan-brick one-storey block, low hip roof and flat-roof additions match footprint/photos.
Five-bay NE front with arched centre three and rectangular side/addition windows is regular.
Limestone architrave/base, quoin piers and festoon block are present.
Lettered frieze absent (acceptable); door/window contradiction at centre bay is main fix.
