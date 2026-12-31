---
nrhp_ref: 84003241
name: St. Thomas Episcopal Church
state: new-hampshire
county: strafford
city: Dover
address: 5 Hale St.
gers_id: 9d87a691-339d-48b2-bece-dbcb2873d570
overture_version: 1
status: finished
held_reason: null
lon: -70.874995825
lat: 43.193140166666666
eave_height_m: 7.0
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003241
sculpt: sculpt.py
anchor:
  lon: -70.874995825
  lat: 43.193140166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000498dbfa3fcb751c0dffdf15eb59845407bdb4c85f8b751c02ba96e89b798454092a4b5b3f9b751c0ac47d04ebc984540a950dd5cfcb751c06bba9ee8ba98454043e7902ffcb751c018d6e830ba984540fba7c06efdb751c0d1292389b9984540ef552b13feb751c0b21ead20bc9845402480f67efeb751c0293ba2e7bb984540b9c903ecfeb751c0631f09a0bd984540a0af0fa100b851c0825259b9bc984540ee4c576600b851c0f988f3cbbb98454004f6e2d503b851c0a12fbdfdb9984540695f2f0304b851c0ca94c5b3ba98454098af816305b851c04d3162fab9984540b655ffd604b851c01fcda2c1b7984540e6dc370804b851c0b416b02eb89845407bcdbc6603b851c08b5bbba3b598454099733ada02b851c0b5368dedb59845400b74379902b851c0263a26e6b49845401df9cd0e02b851c0bb55212fb59845403480b74002b851c044f174f8b59845401ec022bffeb751c09645bcd0b798454019ece126feb751c00278b06ab5984540d875b9d2fcb751c0d8de5d1db6984540498dbfa3fcb751c0dffdf15eb5984540
  bbox:
  - -70.8753289
  - 43.1930206
  - -70.8745435
  - 43.1932869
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

# 84003241 — St. Thomas Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

Stone church, rectangular body, elaborated NW tower: nave gable slate roof, lower lean-to aisle roofs no clerestory; fieldstone walls granite trim/buttresses; tower walls 51ft, circular turret 70ft conical slated cap wrought-iron cross, battlemented tower top, belfry 4 pointed arches wood tracery/louvers, stepped angle/diagonal buttresses; north vestry projection dormered windows+chimney, south organ chamber half-timbered upper gable; side paired sash mullioned rectangular, end walls 3 lancets, chancel lancets; west cloister shed roof bank of windows. Interior 45x67ft +20x26 chancel.

## Match decision

REJECTED top 29b5b455 William Hale House 200m2 (named house) and nearer fragments 9b370844/5e309eb6/c3c8e2c9. Chosen 9d87a691 named Saint Thomas Episcopal Church 968m2 dist45m (25-50m with name convergence), merged church+parish complex; identity confident by name, footprint merged identity_held. Church modelled at west end, parish block east as context mass.
Anchor = footprint ring vertex-mean (-70.874995825, 43.193140166666666), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

5. Fix round (judge HELD 3.40, merged footprint): invented parish/context block east removed - only documented church modelled at west end of merged footprint; aisle windows changed Gothic -> paired mullioned rectangular sash, cloister bank rectangular, lancets kept on end/chancel; vestry dormers and organ-chamber half-timbering added.

Heights eave 7.0 m / total 22.0 m (turret cap 21.3, cross 22.0).
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 84003241 St. Thomas Episcopal Church
Judge agent: separate judge
Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Merged parish block east is invented context mass and aisle windows are Gothic vs paired mullioned sash; separate/verify complex footprint.
footprintProblem: merged
Stone nave with lean-to aisles, NW tower, circular turret/conical cap, battlements and buttresses match evidence.
Belfry pointed arches, end lancets, vestry/organ projections and cloister are represented.
Fieldstone/granite palette and cross finial are correct.
Name identity is confident, but 968 m2 merged church+parish footprint means model extent is not the church alone.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Merged church+parish footprint remains the root outline (model correctly occupies only the west church end); belfry arches are shown on two tower faces rather than four.
footprintProblem: merged
Removing the invented parish block and changing aisle/cloister windows to paired mullioned rectangular sash, keeping end/chancel lancets, fixes the stage-3 largest discrepancy with regular bay rhythm.
Vestry dormers, organ-chamber half-timbering, battlements, circular turret/conical cap and cross match the silhouette evidence; no complexity-without-evidence regression.
Improvement vs prior 3.40.
