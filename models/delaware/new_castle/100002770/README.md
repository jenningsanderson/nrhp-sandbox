---
nrhp_ref: '100002770'
name: Homestead Hall
state: delaware
county: new_castle
city: Townsend
address: 362 Grears Corner Rd.
gers_id: a97eb303-37d0-4e48-ab19-5f3229d166e1
overture_version: 1
status: finished
lon: -75.73533294444445
lat: 39.395427177777776
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002770
anchor:
  lon: -75.73533294444445
  lat: 39.395427177777776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000abf875960fef52c0b5fcc0559eb243405cc823b811ef52c0342a15f99ab243406fac7aaf10ef52c0224f92ae99b2434010093ab50eef52c092883abd9cb243406f84a0fe0eef52c0a4213e0b9db2434028c1d1440eef52c0afc9bf3b9eb24340abf875960fef52c007f5e3e59fb243404575841d10ef52c03e6a02fb9eb24340abf875960fef52c0b5fcc0559eb24340
  bbox:
  - -75.7354565
  - 39.395315
  - -75.7352459
  - 39.3955047
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 100002770 — Homestead Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + exterior Photos 1-7 viewed. c.1773 "two-and-a-half-story, hall-parlor, Georgian-influenced, single-pile brick building", four-bay SE facade in Flemish bond, "two identical doors in the two middle bays" (red in photos), "raised, four-row brick belt course", side-gable standing-seam metal roof (green in photos), exterior SW chimney + interior NE chimney; c.1846 two-story brick kitchen addition on NE gable with corbelled cornice and exterior chimney; one-story frame rear shed; 2002 one-story frame sunroom on SW gable. Modern ag outbuildings not modelled.
No Mapillary used; nomination evidence sufficient.

## Match decision

Top candidate accepted (score >= 34 rule): GERS a97eb303-37d0-4e48-ab19-5f3229d166e1 v1,
score 115.0, dist 0.0 m, area 146.3 m2,
Overture height None, name "Homestead Hall",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Homestead Hall'"], sources ['OpenStreetMap'].
Identity confidence: confident — exact Overture name, point-in-footprint, plan (main + NE kitchen + SW sunroom + rear shed) matches Sec.7.
NRHP point [-75.73538499999995, 39.39539700000006] (never the anchor). Anchor = footprint ring
vertex-mean (-75.73533294444445, 39.395427177777776), unverified.

## Model / stages / heights

1. Massing: Main brick block with paired central doors, deck, belt course, shutters, both chimneys; lower NE kitchen block; pale frame sunroom SW and rear shed with shed roofs; green standing-seam roof colour from photos.
2. Openings/features: doors/windows/bays per Sec.7 and photos above.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys, dormers/porches as documented; lettering not modelled.

Eave 5.6 m, total 8.8 m (see sculpt.py SPEC note).
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Main/sunroom split at u=-8.0 and kitchen/rear-shed splits inferred from text proportions within footprint. Stage-3 re-saved = candidate after roof-colour tweak from photos (noted here per brief). Render checked: paired doors, sunroom glazing, chimneys read.

## Judge reviews

# Judge review — 100002770 (Delaware New Castle tranche NJ2, wave 1)

Separate critical judge; did not sculpt this model. Evidence: README.md + sculpt.py, cached nomination text/photos in cache-NC2, candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ2/ and viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Signature paired facade doors are modelled dark, not the red doors in photos, and the white deck rails flanking them are missing.
footprintProblem: none
Identity confidence: confident

Justification: Massing: 2.5-story single-pile main block, lower 2-story NE kitchen addition, 1-story SW sunroom and rear frame shed match Sec.7/photos. Openings: four-bay facade with two identical middle doors and 2F windows only over outer bays (correct), kitchen three-bay front, glazed sunroom. Features: raised belt course, corbelled kitchen cornice, box cornice, exterior SW + interior NE + kitchen chimneys, board deck and shutters; sunroom glazing reads as dark slabs. Materials: Flemish-bond brick, green standing-seam roofs on all sections per text, pale frame sunroom/shed. Footprint: exact name, point-in-footprint, plan matches; internal splits inferred from proportions.
