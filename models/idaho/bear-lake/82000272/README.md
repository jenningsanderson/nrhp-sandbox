---
nrhp_ref: '82000272'
name: Grunder Cabin and Outbuildings
state: idaho
county: bear-lake
city: Paris
address: E. 1st, North
gers_id: e7c6594b-353e-4372-a9be-5e1f74b34995
overture_version: 1
status: finished
held_reason: null
lon: -111.392658
lat: 42.2293215
eave_height_m: 2.7
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000272
sculpt: sculpt.py
anchor:
  lon: -111.392658
  lat: 42.2293215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000008b0c8af1fd95bc08fc2f5285c1d45409b9141ee22d95bc08fc2f5285c1d45409b9141ee22d95bc0790261a7581d454008b0c8af1fd95bc0790261a7581d454008b0c8af1fd95bc08fc2f5285c1d4540
  bbox:
  - -111.392757
  - 42.229268
  - -111.392559
  - 42.229375
footprint_problem: one-of-several
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 82000272 — Grunder Cabin and Outbuildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Grunder cabin: small Southern-mountain-cabin profile, gabled front section ~16x12ft, 1-story rear lean-to ~12x6ft, facade panel door flanked by two double-hung sash along side wall, blank gable walls (small off-center east opening, later east snowmobile shed), interior brick chimney centered east gable, steep ~45deg shingled roof loft headroom, balloon-frame shiplap little overlap, corner boards lean-to, bedboards gables. Behind: log barn square-notched partitioned half-loft, frame gables hay openings both, north 2nd-story window, south door east section; granary ~10ft square balloon frame shingled gable, exposed studs/interior sheathing; ruined log outbuilding. Photo: cabin from south.

## Match decision

Chosen score 29.2 dist 10.8m area 193.0m2 16.3x11.8m rectangle far larger than 4.9x3.7m cabin: merged cluster envelope. Cabin, barn and granary modelled individually at documented sizes inside it with gaps; ruin unmodelled: one-of-several. Chosen GERS `e7c6594b-353e-4372-a9be-5e1f74b34995` v1, score 29.2,
dist 10.8 m, area 193.0 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.3926580, 42.2293215), never the NRHP point
(-111.39277861899996, 42.22917198600004).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 16.3×11.8 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 2.7 m / total 5.4 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.58, 0.48, 0.38, 1],
roof [0.44, 0.4, 0.36, 1], trim (second tone) [0.72, 0.62, 0.5, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Component placement inside merged envelope inferred; documented sizes honoured, not footprint-filled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000272

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: The granary and barn hay openings are simplified to plain arches/doors and the ruined outbuilding is omitted.
footprintProblem: one-of-several

Nomination/photo: small steep-gabled cabin (~16x12 ft plus lean-to), log barn with half-loft and hay openings, ~10 ft square granary, ruined log outbuilding, in a merged cluster envelope. Model: cabin, barn and granary are modelled individually at documented sizes with gaps inside the envelope, log/shiplap materials and steep roofs reading correctly.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.
