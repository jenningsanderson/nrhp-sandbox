---
nrhp_ref: '84000453'
name: Public School No. 19
state: delaware
county: new_castle
city: Wilmington
address: 801 S. Harrison St.
gers_id: d556aee5-422d-4e71-bf73-25a45f4e479b
overture_version: 2
status: finished
lon: -75.56861155833333
lat: 39.737438175
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000453
anchor:
  lon: -75.56861155833333
  lat: 39.737438175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009016c2c565e452c0bf7d1d3867de43400170479366e452c01aa144f064de434067800bb265e452c0eb083b2064de43409c06fb6566e452c0331d95f661de4340d9cb5b1a64e452c07688241f60de43403200547163e452c075b0fecf61de43402181f56e62e452c0b186302361de43405dfb027a61e452c04a11740f64de434092f41f8862e452c0e4e9a6de64de43407be3ffe961e452c03139ffc066de4340fc732c4a64e452c071ac8bdb68de4340d8dfc8f264e452c019c91ea166de43409016c2c565e452c0bf7d1d3867de4340
  bbox:
  - -75.5687607
  - 39.7373084
  - -75.5684495
  - 39.737575
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000453 — Public School No. 19

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1881 Italianate two-story brick (common bond) Greek-cross plan, east/west arms shorter; low hipped centre roof ending in gabled pediments on three facades, modern shingle; east facade three bays, segmental-arch windows with stone sills/hoodmoulds, paired central windows, stone 1881 plaque, dentilled pediment with bracketed returns and louvered arch window; basement segmental windows with grills, brick water table (Photos 1-2, Sanborn plans).

## Match decision

Top candidate exact name, score 44.8, dist 20.2 m, area 472.5 m2; cruciform footprint matches Greek-cross description. Chosen GERS d556aee5-422d-4e71-bf73-25a45f4e479b v2, score 44.8,
dist 20.2 m, area 472.5 m2, Overture name "Public School No. 19",
height 8.742181777954102, evidence ['dist 20.2m', "name-sim 1.00 'Public School No. 19'"]. NRHP point [-75.56821799999994, 39.737451226000076]
(never the anchor). Anchor = footprint ring vertex-mean (-75.56861155833333, 39.737438175), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering/relief not modelled.

Heights: eave 8.6 m, total 11.6 m. Two stories over basement: eave 8.6 m, hipped centre/pediments 11.6 m from Photos 1-2; Overture height 8.74 m corroborates eave.
Uncertainties: Arm dimensions regularised from footprint; unseen west/south fenestration follows documented rhythm; entrance position from Photo 2 north wing.

5. Stage-5 fix (judge largest discrepancy): removed four steep full arm gables + tall centre hip; now low hipped centre roof (ridge 10.2 m, two overlapping low hips over cross arms) ending in shallow gabled pediments (9.9 m) on east/north/south facades only, west arm cornice-only per Text. Shortened arch windows to segmental proportions, added paired centre-bay lower pair, plaque flush between floors, smaller pediment louver. Render checked: low roof + shallow pediment read as Photos 1-2, no steep wing cluster. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 84000453 Public School No. 19 (separate critical judge NJ25, did not sculpt)

Final scores: 2.5/3.0/3.0/4.0/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Roof is four steep full gables over every cross arm plus a hipped centre, versus the documented low hipped centre roof ending in gabled pediments on three facades.
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Materials judged on sculpt WALL palette/texture (renderer ignores wall texture and shows beige).

Justification: Massing/roof: Greek-cross plan correct, but arm roofs are far too tall/steep and read as a cluster of gabled wings, not the low Italianate roof in Photos 1-2. Openings/bays: regular two-floor bays and basement windows, but 'arch' openings are too tall/pointed for segmental-arch windows and the paired centre bay lacks its lower pair. Features: pediment louver, brackets, water table and plaque present, plaque placement/float reads wrong in render. Materials/color: brick palette/texture and dark shingle roof correct. Footprint fit: cruciform footprint matches Greek-cross description and Sanborn plans; arm dimensions regularised.

Identity: Correct building; exact name and cruciform plan converge.

## Re-judge NR21 (separate judge, did not sculpt/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge scores: 3.5/3.5/3.0/4.0/3.5 = 3.60
Verdict: PASS
Largest discrepancy: 1881 plaque still renders as a floating dark shard on the east facade, and the two overlapping low hips intersect in messy planes rather than one clean hipped centre roof.
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Materials judged on sculpt palette/texture (WALL brick [0.5,0.29,0.23], TEXTURE=brick, dark shingle roof; renderer shows beige). Stage-5 fix verified vs stage-3 render and Photos 1-2/Sanborn: four steep arm gables and tall centre hip are gone, replaced by low hips (10.2 m) ending in shallow pediments (9.9 m) on east/north/south only, west arm cornice-only, as documented; no regression in bay regularity — paired centre-bay windows now present on both floors, segmental proportions shortened, pediment louver smaller. Remaining defects are the plaque shard and hip-plane intersections, plus regularised arm dimensions; identity correct (exact-name cruciform Greek-cross footprint).
