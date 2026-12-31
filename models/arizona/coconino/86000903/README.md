---
nrhp_ref: '86000903'
name: Flagstaff Armory
state: arizona
county: coconino
city: Flagstaff
address: 503 S. Milton
gers_id: 530aa42c-7bb8-40cd-8c6b-0b4e0e89ed50
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.65653865555556
lat: 35.19539576666667
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000903
sculpt: sculpt.py
anchor:
  lon: -111.65653865555556
  lat: 35.19539576666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000006610c41effe95bc09b20ea3e009941403d388e0efee95bc0bc5aeecc04994140c0f4ac5a08ea5bc0422619390b9941408449f1f109ea5bc08d4c1b69049941405644f23a07ea5bc0f9646ab702994140bbf2599e07ea5bc0a039460d019941401586127706ea5bc0b895b954009941408c74f51906ea5bc00b8edce401994140dc291dacffe95bc06c8e18e2fd9841406610c41effe95bc09b20ea3e00994140
  bbox:
  - -111.656857
  - 35.1952479
  - -111.6561314
  - 35.195655
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000903 — Flagstaff Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 2.60 (see JUDGE.md).

## Evidence

Text+Photos not digitized (NPS placeholder). NPS asset: 1920, Grim & Solberg, Late 19th/20th Century Revivals. Mapillary 1387984049077409 by nthp_gis (CC BY-SA) viewed at distance: large armory hall, Mission/Spanish Revival arched front parapet gable with big arched window/doorway, tan stucco/stone walls, red tile accents, long drill-hall massing; now grocery. Footprint 1561m2 point-in-footprint.

## Match decision

Chosen GERS `530aa42c-7bb8-40cd-8c6b-0b4e0e89ed50` v4, score 90.0, dist 0.0 m,
area 1561.0 m², margin 90.0 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.65653865555556, 35.19539576666667), never the NRHP point (-111.65638374699995, 35.19531023800005).
Identity/held flags: awaiting independent judge; NPS text/photos not digitized, form from Mapillary distance view + asset metadata; footprint L-shaped/merged edges simplified to hall block

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.0×46.0 m hall + L wing centred
   (OU,OV)=(-4.0,2.0) in footprint frame, front (+v) azimuth 105°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): L-plan made legible with attached side wing (own gable roof, regular arched panes) instead of plain rectangle; Mission parapet rebuilt stepped across full front with red-tile caps and front pilasters; stucco/tile palette differentiated; side arched windows remain inferred regular rhythm, labelled as such. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 6.2 m / total 9.6 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stucco texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000903 (az6-1, separate critical judge, never sculptor)

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: evidence is a distant Mapillary view only (NPS text/photos not digitized) and the L-shaped/merged 1561 m2 footprint is simplified to a plain 28x46 m gabled hall; regular arched side windows are inferred, not documented
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Mission arched parapet, big arched front opening, stucco palette with red-tile accent and long drill-hall massing are plausible from the distance view, but parapet reads as a small applied panel in render and openings/features cannot be verified against nomination evidence. Identity of footprint is strong (point-in-footprint, score 90) but its shape is not the modelled rectangle.

Regression/detail check: No window irregularity regression, but regularity itself is unevidenced here; silhouette parapet present, no invented tower/dormer. Scores capped by evidence quality.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 3/2/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: evidence is distant Mapillary only (NPS text/photos not digitized), L-shaped/merged 1561 m2 footprint still simplified, and stage-5 full red-tile roof overstates documented red-tile accents
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Side wing and stepped full-front Mission parapet with pilasters improve L-plan/parapet legibility vs plain stage-3 rectangle, but parapet still reads small at far end in render, arched side windows remain inferred regular rhythm, and stucco walls with an entirely red gable roof contradict distant-view evidence (tan parapet/walls, red accents, no red roof visible). Identity point-in-footprint strong, shape/evidence caps scores.

Regression/detail check: Regression vs stage-3: materials regressed (accent promoted to full roof); window regularity itself is unevidenced. No invented tower/dormer; parapet silhouette present but under-scaled.
