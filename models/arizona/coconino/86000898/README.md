---
nrhp_ref: '86000898'
name: Prochnow House
state: arizona
county: coconino
city: Flagstaff
address: 304 S. Elden
gers_id: 6be73c95-cd30-451b-afc0-f675b4106e70
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64554534999999
lat: 35.1923124
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000898
sculpt: sculpt.py
anchor:
  lon: -111.64554534999999
  lat: 35.1923124
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006baf4f4a52e95bc039b93a5b9b984140c046edd94ee95bc033e25d899b984140727b93f04ee95bc049e47107a09841401de4f56052e95bc04fbb4ed99f9841406baf4f4a52e95bc039b93a5b9b984140
  bbox:
  - -111.645653
  - 35.1922411
  - -111.6454377
  - 35.1923837
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000898 — Prochnow House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.00 (see JUDGE.md).

## Evidence

Text not digitized; Photos PDF = Arizona inventory form + photo viewed: Prochnow House ca.1898, Neo-Colonial, 1 story, 50x50 ft, wood/clapboard, stone foundation, hip roof with Queen Anne octagonal turret (asphalt shingles), box cornice, 1/1 double-hung wood windows, recessed central wood entry, recessed hip-roof porch with wood posts and low wall, corbelled ornament. Photo: octagonal turret at right/front corner with conical cap, wide eaves.

## Match decision

Chosen GERS `6be73c95-cd30-451b-afc0-f675b4106e70` v2, score 35.0, dist 5.0 m,
area 289.7 m², margin 17.6 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.64554534999999, 35.1923124), never the NRHP point (-111.64570478199994, 35.19230198300005).
Identity/held flags: awaiting independent judge; text not digitized, inventory-form evidence only

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×15.2 m modelled block centred
   (OU,OV)=(0.0,-1.0) in footprint frame, front (+v) azimuth 90°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): block set to documented 50x50ft (15.2x15.2m) centred within oversize 289.7m2 footprint; octagonal turret moved proud of corner/eave (r2.3 to 5.0m, conical cap to 8.6m) with regular front/side/diagonal turret panes; stone foundation band. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 4.2 m / total 8.0 m from documented stories/form
and photo proportion. Wall/roof/accent palette and clapboard texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000898 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint 289.7 m2 is ~25% larger than the documented 50x50 ft (232 m2) house, and the signature octagonal turret is swallowed by the hip roof in render, reading as a plain corner rather than a conical-capped turret
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory-form evidence only (text not digitized). Hip roof, recessed hip porch with posts/low wall, box cornice band and clapboard palette are correct in kind; turret cylinder+cone exist in script but barely legible. Openings are generic regular 1/1 rhythm with no turret windows modelled.

Regression/detail check: Window regularity fine; silhouette check: turret cap present but under-scaled, no invented chimney/dormer. Complexity matches evidence level.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Overture footprint 289.7 m2 remains ~25% larger than documented 50x50 ft (232 m2) house, so placement of the centred documented block within it is unverified
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Documented 15.2x15.2 m block centred in oversize footprint; octagonal turret now proud of corner/eave with regular front/side/diagonal panes and conical cap legible in render vs swallowed turret at stage-3; recessed hip porch, box cornice, clapboard palette, stone foundation band match inventory form/photo. Footprint fit capped by oversize polygon.

Regression/detail check: No regression: turret/opening panes regular, no invented chimney/dormer; silhouette turret cap now reads, though cap merges into main hip at some angles.
