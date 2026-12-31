---
nrhp_ref: '77000386'
name: Amstel House
state: delaware
county: new_castle
city: New Castle
address: Delaware and 4th Sts.
gers_id: a3cb82fa-b28b-436b-8a0d-df6ee4c44c18
overture_version: 2
status: finished
lon: -75.56490702222223
lat: 39.66067918888889
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000386
anchor:
  lon: -75.56490702222223
  lat: 39.66067918888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a3b1513129e452c0e63b9dd090d44340f814a52927e452c0404b57b08dd4434017d8632225e452c0e63b9dd090d443400af9fb2026e452c068b85c5892d443401c052dc926e452c0c279275591d4434033164d6727e452c05c806c4892d4434033897ac127e452c06e0503be91d44340d4f36e2c28e452c062b36d6292d44340a3b1513129e452c0e63b9dd090d44340
  bbox:
  - -75.5650142
  - 39.660574
  - -75.5647665
  - 39.6607173
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000386 — Amstel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Identity confidence: confident — exact name 'Amstel House Museum', point-in-footprint, score 109.4, dist 0.0 m, area 180.7 m2. Chosen GERS a3cb82fa-b28b-436b-8a0d-df6ee4c44c18 v2,
score 109.4, dist 0.0 m, area 180.7 m2,
Overture height 7.714385509490967, name 'Amstel House Museum', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.77 'Amstel House Museum'"].
NRHP point [-75.56490781599996, 39.660698841000055] (never the anchor). Anchor = footprint ring
vertex-mean (-75.56490702222223, 39.66067918888889), unverified.

## Evidence

Text: "The five-bay facade of the Amstel House fronts on Fourth Street and is embellished with a moulded brick water table and a protruding two-brick belt course"; "The broad gable is pedimented with cove cornices"; "Three windows pierce the gable and there is a dormer on the south side of the shingled roof"; segmental arches, nine-over-nine sash, classical frontispiece with broken pediment; wing was earlier Delaware-St house, stuccoed connector. Photo 1 exterior from southeast viewed (Photo 2 interior).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices, porches,
   chimneys/dormers as documented; lettering not modelled.

Form modelled: Main 2-story Flemish-bond brick block, pedimented SE gable facade five bays with centre door/frontispiece, three gable windows, SW-slope dormer, belt course/water table; lower NW wing arm + stucco connector, kitchen chimney.

Heights: eave 6.2 m, total 9.2 m (see sculpt.py
SPEC note for derivation).

## Uncertainties / footprint problems

Main/wing split of L footprint inferred (main u1.9..9.3, wing arm NW); facade width 15.1 m in footprint is broad for five bays — footprint may include later fabric. NE garden elevation openings inferred minimal per text (parlor side no windows). Overture height 7.71 m between eave/ridge.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised (candidate re-copied to stage-3 where noted).

## Judge reviews

# Judge — 77000386 Amstel House (NJ12, separate critical judge)

Final scores: 3.0/4.5/4.0/4.0/3.0 = 3.70
Verdict: PASS
Largest discrepancy: Main block is a wide shallow slab (15.1 m facade x 7.4 m deep), broader and thinner than the house in Photo 1.
footprintProblem: unsure-match

Identity confidence: confident — exact Overture name 'Amstel House Museum', point-in-footprint, score 109.4.
Justification: Massing/roof 3.0 — pedimented gable-end main block, lower wing and connector are right in kind, but proportions are stretched wide/shallow and the roof mass dominates the render. Openings/bays 4.5 — five-bay facade with centre door, segmental-arch first floor, and three gable windows exactly as text/Photo 1; side rhythm regular. Features 4.0 — belt course, water table, cove cornice band, frontispiece cap/columns, south dormer and chimneys all present; frontispiece broken pediment is simplified to a slab. Materials/color 4.0 — Flemish-bond brick palette with shingled roof in sculpt.py (render beige is the untextured-wall default). Footprint fit 3.0 — L footprint decomposition is inferred and the broad facade suggests later fabric is included; anchor unverified.
