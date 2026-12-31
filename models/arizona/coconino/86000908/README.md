---
nrhp_ref: '86000908'
name: C & M Garage
state: arizona
county: coconino
city: Flagstaff
address: 204 S. Milton Rd.
gers_id: dbe02343-2d3e-4ed2-88b1-4a06a2441527
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.6541721
lat: 35.19561318333333
eave_height_m: 4.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000908.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000908.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000908
sculpt: sculpt.py
anchor:
  lon: -111.6541721
  lat: 35.19561318333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000052e053efdfe95bc0ea48e47107994140eef5a402dde95bc06842ee7d059941403c0c5295dbe95bc030e939330b99414053454ce4dde95bc0056454be0c994140edaa5159dee95bc0060e68e90a9941403b5c06f7dee95bc048591a530b99414052e053efdfe95bc0ea48e47107994140
  bbox:
  - -111.6542929
  - 35.1954801
  - -111.6540273
  - 35.1957014
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000908 — C & M Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 2.80 (see JUDGE.md).

## Evidence

Text not digitized; Photos PDF = inventory form + photo viewed: C&M Garage 1926, Commercial, 1.5 stories, 40x80 ft, wood frame, pressed-metal wall sheathing/surfaces, concrete foundation, gable roof corrugated metal, exposed rafters and stepped parapet, 1/1 double-hung wood windows, central entry and open bays on north, metal addition at north. Photo: long low garage, stepped parapet sign tower at east end lettered C&M, large open service bays, flat canopy over forecourt.

## Match decision

Chosen GERS `dbe02343-2d3e-4ed2-88b1-4a06a2441527` v2, score 37.9, dist 2.1 m,
area 340.3 m², margin 23.2 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.6541721, 35.19561318333333), never the NRHP point (-111.65407851899994, 35.19550306900004).
Identity/held flags: awaiting independent judge; text not digitized, inventory-form evidence; lettering not modelled

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×12.2 m modelled block centred
   (OU,OV)=(0.0,-3.0) in footprint frame, front (+v) azimuth 345°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): block set to documented 80x40ft (24.0x12.2m); large open service bays as wide dark openings with door slats flanking central entry on front; flat forecourt canopy deepened on front with fascia and columns; pressed-metal seam texture (not stucco), stepped parapet sign panel plain, no lettering. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 4.8 m / total 7.2 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stucco texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000908 (az6-1, separate critical judge, never sculptor)

Scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: large open service bays and flat forecourt canopy do not read on the front in render — bays are modelled as plain rectangular windows and the canopy is on the far side
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory form+photo: long low 1.5-story garage, stepped parapet sign tower at east end, pressed-metal sheathing, corrugated-metal gable roof. Sign tower/parapet and grey metal roof are captured; stucco texture is wrong for pressed metal and C&M lettering absent (acceptable, noted). Footprint 340.3 m2 vs documented 40x80 ft (297 m2) plus north metal addition is plausible.

Regression/detail check: Side windows regular; silhouette sign tower correct in kind, no invented chimney/dormer. Front bay rhythm is the regression-risk area: open bays must not become regular windows.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: large open service bays and flat forecourt canopy are modelled on the front (+v, far side in fixed render view) but do not read in the standard render; north metal addition absent and C&M lettering not modelled
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Block set to documented 24.0x12.2 m (80x40 ft); wide dark service bays with door slats flanking central entry and deepened flat canopy with fascia/columns verified in sculpt geometry, stepped parapet sign tower retained plain, grey corrugated-metal roof palette correct. Pressed-metal walls still use clapboard seam texture (seam courses, wrong texture name/kind), holding materials at 3. Footprint 340.3 m2 vs documented 297 m2 plus north addition plausible.

Regression/detail check: No window-regularity regression: service bays are wide dark openings, not regular windows (stage-3 defect addressed in geometry); silhouette sign tower correct, no invented chimney/dormer. Front legibility in render remains the regression-risk/detail gap.
