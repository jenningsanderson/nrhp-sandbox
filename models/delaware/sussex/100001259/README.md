---
nrhp_ref: '100001259'
name: Dinker-Irvin Cottage
state: delaware
county: sussex
city: Bethany Beach
address: 318 Garfield Pkwy. Extended (moved 2017 from 310)
gers_id: 89ced6e3-ae56-46d4-8a80-b6bd6f77828d
overture_version: 4
status: finished
lon: -75.06098585000001
lat: 38.5378385
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001259
anchor:
  lon: -75.06098585000001
  lat: 38.5378385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000379dae38e6c352c0f26fe18ad5444340496760e4e5c352c07f8eeacfd94443403005b529e8c352c0a897ce3dda4443401e3b037ee8c352c01b79c5f8d5444340379dae38e6c352c0f26fe18ad5444340
  bbox:
  - -75.0610652
  - 38.5377668
  - -75.0609065
  - 38.5379102
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: a56a741c-fb98-442c-ab94-13bcb97ae9c9
  judge_agent: 9007a949-e213-4d24-8c75-247268b664b0
  fix_agent: 47835870-f2d7-4c42-b8aa-25bc8aa8bc1c
  rejudge_agent: 7d11c454-e2d1-4c06-97d4-eb1950839a22
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001259 — Dinker-Irvin Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1/2/3.gltf` saved; stage-3 = candidate geometry.

## Evidence
NPS Text Sec.7 + embedded historic photos/figures; separate Photos PDF not digitized. No Mapillary. Quoted specifics are in the sculpt.py docstring.

## Match decision
REASSIGNED, see sculpt.py docstring: matcher top d7bbf3ef score 34.5/5.5m/206.3m2 at old 310 site rejected; chosen 89ced6e3 contains nomination coords 38.537867,-75.061023, centroid ~4.6m, 176.2m2, ML rectangle oversize vs documented 35x43ft (140m2). Identity confident (address+coords+size), footprint too-big.
Anchor = footprint ring vertex-mean (-75.06098585000001, 38.5378385), never the NRHP point.

## Stages / uncertainties
1 massing: main+cross gable+wrap porch. 2 openings: door/1-1 sash/green shutters/knee wall/8 columns/steps/dormer. 3 materials: white cut-shingle courses, grey asphalt, green accent. Uncertainties: current-condition photos are email thumbnails in Text PDF; chimney placement inferred; porch screening not modelled.

Stage 5 fix: plan rescaled to documented 35x43 ft (10.67x13.11 m) centred on anchor instead of filling oversize ML rectangle; wrap-around side-porch shed roofs, side columns with plinths, and dark screening added (side knee walls were roofless); paired E/W gable sash, paired NW-corner sash, recessed E/W porch entrances, SW shed sash, and green shutters on all documented sash groups added; inferred chimney removed (not in Sec.7/photos). Render checked vs nomination photos/text; screening reads dark grey, columns/knee wall wrap.

## Judge reviews

# Judge review — 100001259 Dinker-Irvin Cottage (independent judge, did not sculpt)

Final scores: 3.5/3.0/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Model fills the oversize ML rectangle (12.0x14.2 m, ~176 m2) instead of the documented 35x43 ft (10.7x13.1 m, ~140 m2) cottage, so the whole house reads too big and the side porch knee-walls run roofless.
footprintProblem: too-big

Identity: Confident this is the right building/footprint — reassignment away from the stale 310 Garfield site is correct (cottage moved to 318 in 2017), nomination coordinates fall inside the chosen footprint, and address/size converge. The footprint itself is an oversize ML rectangle merging porch/deck.

- Massing/roof 3.5: Main gable + north projected cross-gable + hipped porch roof + SW shed addition + south shed dormer all present and correctly oriented. But the porch roof only covers the front strip; the wrap-around side porches have knee walls with no roof or columns, and overall proportions are inflated by the footprint.
- Openings/bays 3.0: Center door, flanking 1/1 sash, and double cross-gable window match Sec. 7. Missing the paired second-floor sash in the east and west gable ends, the paired NW-corner windows, and the recessed east/west porch entrances; green shutters appear on only some windows.
- Features 3.0: Eight front columns, 2'4" knee wall, and 4 steps are modelled; no porch screening, columns do not wrap the sides, tapered/panelled column detail absent, and the chimney is inferred (not described in Sec. 7).
- Materials/color 3.5: White walls, grey asphalt roof, and green shutters are right. Clapboard texture stands in for white cut shingles, and the foundation is cream trim rather than sand-coloured rock-faced split block.
- Footprint fit 2.5: Exact fill of the Overture outline, but that outline is ~26% larger in area than the documented cottage; identity is right, size is not.

## Re-Judge (stage 5, independent re-judge, did not sculpt or fix)
Re-Judge scores: 4.0/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Green accent is used for the sash themselves as well as the shutters, so windows/shutters merge into green blocks and a few shutter pairs sit on the cross-gable side walls rather than flanking their sash.
footprintProblem: too-big

Stage-5 fixed the initial largest discrepancy: yes — plan rescaled to the documented 35x43 ft (10.67x13.11 m) centred on the anchor instead of filling the oversize ML rectangle, and the side porches now have shed roofs, screening, knee walls and wrapping columns. Massing/roof 4.0: main gable, north projected cross-gable, hipped front porch roof, wrap-around side porch roofs, SW shed addition and south shed dormer all present and correctly oriented in fresh multi-angle renders vs Sec.7/historic photos; porch roof junctions are a little disjoint. Openings/bays 3.5: centre door, flanking 1/1 sash, double cross-gable window, paired E/W gable sash, paired NW-corner sash and recessed E/W porch entrances now modelled with regular rhythm; shutter placement/colour merge noted above. Features 3.5: eight front columns plus side columns, 2'4" knee wall, screening, 4 steps; columns are not tapered/panelled, screening reads solid dark, and the inferred chimney was correctly removed (no invented silhouette detail). Materials/color 3.5: white walls, grey asphalt roof, green shutters correct; clapboard texture stands in for white cut shingles and foundation is cream trim rather than sand rock-faced block. Footprint fit 3.5: identity confident (318 Garfield, nomination coords inside footprint) and size now documented, but the model is deliberately inset from the too-big Overture outline and the anchor remains unverified. No regression/complexity without evidence found. Note: no stage-5 note was appended to README (stage-5 changes are documented in sculpt.py comments only).
