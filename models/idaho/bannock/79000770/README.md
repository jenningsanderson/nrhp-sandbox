---
nrhp_ref: '79000770'
name: Riverside Inn
state: idaho
county: bannock
city: Lava Hot Springs
address: 112 Portneuf Ave.
gers_id: b58d3702-0036-4f3c-87f1-8063d57dc859
overture_version: 2
status: finished
held_reason: null
lon: -112.00860005
lat: 42.619818225
eave_height_m: 10.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000770
sculpt: sculpt.py
anchor:
  lon: -112.00860005
  lat: 42.619818225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000378b178b005cc079a004ec594f4540cf75d0db8e005cc0673513c2594f45403a88e7b68e005cc04d96a47c524f45406c49a2f28a005cc0ca41bfa5524f454000378b178b005cc079a004ec594f4540
  bbox:
  - -112.0087194
  - 42.6197048
  - -112.0084807
  - 42.6199317
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000770 — Riverside Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1914 three-story red-brick Colonial Revival inn on Portneuf River, symmetrical facade, dentils + paired sheet-metal modillions under flared eaves, flat-arched windows, outset brick quoins, monumental outset pedimented two-tiered portico, open porch below overlooks river approached steps east, pairs square+Doric columns, low wooden balustrade rectilinear. Exterior photo: long hip-roof block, regular sash, portico end, sign on roof (lettering not modelled).

## Match decision

Chosen b58d3702 v2 score90 point-in-footprint area462m2 18.8x24.6m. Rejected cfb71a82 neighbor 31m.
Anchor = footprint ring vertex-mean (-112.008600050, 42.619818225), never the NRHP point
(-112.00857807899996, 42.619867698000064). Overture 2026-12-16.0, GERS b58d3702-0036-4f3c-87f1-8063d57dc859 v2,
score 90.0, dist 0.0m, area 462.4m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 18.8x24.6 m frame u at 1.7° (see sculpt.py), roof/tower massing per nomination. Long facade -u? Model front = -v short? Footprint depth v 24.6 long axis N-S; river facade taken as -u long face, portico center -u. Windows regular documented symmetry, not invented grid beyond 3 floors.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 10.6 m / total 13.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.3, 0.24, 1], roof [0.38, 0.34, 0.3, 1], accent [0.88, 0.82, 0.7, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 79000770

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Two-tier pedimented portico is small/curved-roofed and end walls blank.
footprintProblem: none — point-in-footprint, area 462m2

Three-story red-brick hip block, regular flat-arched windows, quoins and portico present.
