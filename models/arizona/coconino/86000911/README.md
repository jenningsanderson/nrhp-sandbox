---
nrhp_ref: '86000911'
name: Presbyterian Church Parsonage
state: arizona
county: coconino
city: Flagstaff
address: 15 E. Cherry
gers_id: 869bba8a-08fa-4c4d-88e2-ef2dbe058939
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.6473037625
lat: 35.1999065375
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000911
sculpt: sculpt.py
anchor:
  lon: -111.6473037625
  lat: 35.1999065375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006eabb4206fe95bc0549d1f9095994140860728686ee95bc0258f4c2c959941408cc7fb276ee95bc0bff1b5679699414004fe953a6de95bc0cb715de79599414015527e526de95bc0d1ec15719599414075a50aeb6be95bc05b8ea1ad94994140f30ea6176be95bc0b2c7fabc98994140ce8877256ee95bc0e17371659a9941406eabb4206fe95bc0549d1f9095994140
  bbox:
  - -111.6474077
  - 35.1998498
  - -111.6471614
  - 35.2000243
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000911 — Presbyterian Church Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.20 (see JUDGE.md).

## Evidence

Text not digitized; Photos PDF = inventory form + photo viewed: Presbyterian Church Parsonage 1893, Queen Anne, 2 stories, 60x40 ft, wood/clapboard, stone foundation, gable roof asphalt shingles, box cornice, 1/1 double-hung wood + casement/fixed windows, recessed/offset entry, pedimented hip-roof porch with wood posts, flat-roof south addition post-historic. Photo: two-story clapboard house, front gable dormer-like cross gable, wide porch.

## Match decision

Chosen GERS `869bba8a-08fa-4c4d-88e2-ef2dbe058939` v2, score 29.6, dist 10.4 m,
area 260.5 m², margin 0.7 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.6473037625, 35.1999065375), never the NRHP point (-111.64708301299999, 35.19986883100006).
Identity/held flags: awaiting independent judge; identity_held: nearest 10.4m/260m2 chosen over 11.1m/388m2 by documented 60x40ft (223m2) size convergence; text not digitized

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×12.2 m modelled block centred
   (OU,OV)=(-1.5,-1.5) in footprint frame, front (+v) azimuth 180°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): block set to documented 60x40ft (18.0x12.2m) centred; front cross-gable rebuilt as projecting gable bay through eave (not a dormer) with regular pane; flat-roof south addition added attached at rear; pedimented hip porch retained. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 6.4 m / total 9.6 m from documented stories/form
and photo proportion. Wall/roof/accent palette and clapboard texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000911 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: identity held — chosen footprint 260.5 m2 at 10.4 m (score 29.6, margin 0.7) over a 388 m2 rival at 11.1 m by size convergence with documented 60x40 ft (223 m2) only; front cross-gable is rendered as a dormer
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory form+photo: 2-story clapboard Queen Anne parsonage, gable roof, pedimented hip porch with posts, offset entry. Model captures porch/pediment, two-story rhythm and clapboard palette; flat-roof south addition omitted. Scores capped by identity uncertainty per README held_reason.

Regression/detail check: Window rhythm regular both floors; silhouette porch pediment present, dormer-vs-cross-gable is the detail error; no invented chimney/signage.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: identity held — chosen footprint 260.5 m2 at 10.4 m (score 29.6, margin 0.7) over 388 m2 rival at 11.1 m by size convergence with documented 60x40 ft (223 m2) only
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Block set to documented 18.0x12.2 m centred, front cross-gable rebuilt as projecting gable bay through eave (not dormer, fixing stage-3 detail error), flat-roof south addition added at rear, pedimented hip porch retained. Two-story clapboard Queen Anne massing/rhythm and palette match inventory form/photo; identity uncertainty caps footprint and verdict.

Regression/detail check: No regression vs stage-3: window rhythm regular both floors, cross-gable vs dormer silhouette corrected, no invented chimney/signage.
