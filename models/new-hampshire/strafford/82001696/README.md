---
nrhp_ref: 82001696
name: First Parish Church
state: new-hampshire
county: strafford
city: Dover
address: 218 Central Ave.
gers_id: dfb6d9f8-ab5c-4a07-931e-9606102be0ab
overture_version: 2
status: finished
held_reason: null
lon: -70.87396692222222
lat: 43.191177116666665
eave_height_m: 9.3
total_height_m: 44.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001696.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001696.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001696
sculpt: sculpt.py
anchor:
  lon: -70.87396692222222
  lat: 43.191177116666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000cd823fb2efb751c0ac6b596375984540a5b3dd4eecb751c0bfe2ba7372984540c39e76f8ebb751c0d738f647739845402e55698bebb751c024a82be972984540947fd2f5e9b751c0d5b6bccd7698454088d11852eab751c0a58e441e77984540e26135f1e9b751c02e58aa0b78984540098a1f63eeb751c04fac53e57b98454050c3b7b0eeb751c0eb8abe277b9845401418fc47f0b751c0ae9ae7887c9845400e89d6e5efb751c0f5a2d1787d9845404f8cd1dff0b751c0f5b63e517e984540797eac3bf1b751c025276e707d984540d70ae423f3b751c02a5437177f98454094128255f5b751c08683ceb57998454072a43330f2b751c0cfdfdffb76984540f5238ff1f2b751c0530ceb2175984540c08cce9ef0b751c05a8ddb1e73984540cd823fb2efb751c0ac6b596375984540
  bbox:
  - -70.874349
  - 43.1909928
  - -70.8736537
  - 43.1913785
publishable: true
footprint_problem: merged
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
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001696 — First Parish Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

Rectangular brick church 86.5x68ft, 30.5ft to eaves; each side four tall arched recesses with elongated arched windows; east front pavilion projecting 6.5ft, three arched recesses (door below, arched window above), stepped parapets ~5ft above slate roof, pediment with lunette; wooden steeple: square clock stage (dials N/S/E), balustrade with urn finials, octagonal Ionic belfry louvered, octagonal lantern glazed, octagonal spire, total 146ft, pineapple finial+weathervock; rear brick chapel/parish house 1888-89. Photo viewed: front+north side, clock tower, parish house behind.

## Match decision

REJECTED all five tranche candidates (79-160m2 houses around NRHP point 43.1822, ~1km south of Church/Central corner): wrong identity/size for 86.5x68ft church. Reassigned to named footprint dfb6d9f8 First Parish Congregational Church 1256m2 (church+parish house merged) from same tranche file (Wyatt candidate list), at Church/Central corner diagonally across from Wyatt House per its nomination; identity confident by name, footprint merged so identity_held/footprint fit flagged.
Anchor = footprint ring vertex-mean (-70.87396692222222, 43.191177116666665), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

Heights eave 9.3 m / total 44.5 m from nomination dimensions/form and
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82001696 First Parish Church
Judge agent: separate judge
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Parish-house openings are invented within merged footprint and spire proportion/lunette need checking against photo; separate church/parish masses visually.
footprintProblem: merged
Brick church dimensions match 86.5x68 ft, with four arched side bays and three-bay east pavilion.
Clock stage, octagonal belfry/lantern/spire, urn finials and pineapple/weathervane reach documented 146 ft.
Stepped parapets and arched recess rhythm are represented.
Identity is name-confident, but footprint merges church and parish house, limiting footprint fit.
