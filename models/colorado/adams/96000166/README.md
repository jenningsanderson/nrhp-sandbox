---
nrhp_ref: 96000166
name: Gregory, William J., House
state: colorado
county: adams
city: Westminster
address: 8140 Lowell Blvd.
gers_id: 29c36b98-bdfd-4764-9f1b-1365c4a0fbb3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.03406315
lat: 39.8443431
eave_height_m: 5.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000166
sculpt: sculpt.py
anchor:
  lon: -105.03406315
  lat: 39.8443431
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2a83e462f425ac0c03c091115ec434011c880472f425ac06e1c0cd011ec434025f72ae82c425ac0afdd87cd11ec4340c5d7e8e62c425ac001fe840e15ec4340b2a83e462f425ac0c03c091115ec4340
  bbox:
  - -105.0341357
  - 39.8442933
  - -105.0339906
  - 39.8443929
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000166 — Gregory, William J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (south gambrel/dormer/porch))

Two-and-a-half-story Dutch Colonial Revival brick dwelling, red/dark-brown Flemish bond, concrete foundation rusticated west. Side gambrel roof with flared boxed eaves, composition shingles, short brick chimney, original two-story shed-roofed central dormer with bands of three sash each story. South facade broad porch under flared eaves on brick piers with solid brick balustrade; glazed front door, sash/transom windows.

## Match decision

Named candidate score 55.2 at 1.1 m, margin 49.2.
Chosen GERS `29c36b98-bdfd-4764-9f1b-1365c4a0fbb3` v2, score 55.2, dist 1.1 m,
area 136 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.8731815814971924.
Anchor = footprint ring vertex-mean (-105.03406315, 39.8443431), never the NRHP point [-105.03408333899995, 39.84440236000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.4×11.0 m block (u at -0.2°, front S), gambrel-approximated steep gable block (flare bands).
2. Openings/features: sash rows, central dormer bands, porch door.
3. Refinement: south porch piers/balustrade, chimney, date panels.

Heights eave 5.6 m / total 9.8 m — Eave 5.6m/total 9.8m 2.5-story gambrel photo proportion; Overture 3.87m is eave artefact.
Gaps/inference: Gambrel profile approximated by steep gable + flare boxes; east additions not modelled. Mapillary not used.

## Judge reviews

# Independent judge — adams/96000166

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/5 = 3.40
Verdict: HELD
Largest discrepancy: Side gambrel approximated as steep gable with flare bands; two-story dormer bands and Flemish-bond brick not reproduced.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
