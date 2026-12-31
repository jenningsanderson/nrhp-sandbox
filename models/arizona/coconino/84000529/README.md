---
nrhp_ref: '84000529'
name: Ashurst House
state: arizona
county: coconino
city: Flagstaff
address: 417-421 W. Aspen Ave.
gers_id: 4a44dcae-87f5-47a9-aea3-74af490e2546
overture_version: 2
status: finished
held_reason: null
lon: -111.6541252
lat: 35.199899200000004
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000529
sculpt: sculpt.py
anchor:
  lon: -111.6541252
  lat: 35.199899200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005479967bdce95bc054f943d8959941400dcdd0d3dbe95bc03b7df3d198994140d63d0d73dde95bc07c80eecb999941409af1118cdee95bc0780371c39499414053454ce4dde95bc0deb4746094994140d06630a1dde95bc09059ac9795994140e8c2a3e8dce95bc0fb0f9f2a95994140bf15e4c2dce95bc090e3e203969941405479967bdce95bc054f943d895994140
  bbox:
  - -111.6542082
  - 35.1998406
  - -111.6540422
  - 35.200006
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 84000529 — Ashurst House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.00 (see JUDGE.md).

## Evidence

Section 7 + Photos viewed: 1897 1.5-story vernacular Queen Anne brick cottage ca.54x30 ft, full-width north veranda (three-bay, turned posts, wrought-iron railings), central stained-glass doorway with transom flanked by tall paired 1/1 segmental-arch windows, dogtooth corbelling, boxed cornice, pyramidal hip roof (asbestos shingles) with central gabled dormer + offset pedimented gable end (imbricated shingles, 1/1 windows), corbelled brick chimney at hip apex + secondary west chimney, raised painted-brick water table. Stanfill Cottage to rear is separate candidate, not modelled.

## Match decision

Chosen GERS `4a44dcae-87f5-47a9-aea3-74af490e2546` v2, score 61.2, dist 3.8 m,
area 142.9 m², margin 27.8 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.6541252, 35.199899200000004), never the NRHP point (-111.65411327999999, 35.19983100300004).
Identity/held flags: awaiting independent judge; Stanfill Cottage (second contributing building) not modelled, main house only

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.5×16.0 m modelled block centred
   (OU,OV)=(-0.5,0.5) in footprint frame, front (+v) azimuth 15°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): axis retained as documented (nomination: ca.54ft DEEP x 30ft wide, long 54ft west elevation with four windows; judge's long-north-front reading is contradicted by Section 7, so no 90-degree rotation); north veranda front made legible with paired segmental-arch panes flanking central door, stained-glass transom, dogtooth corbelling brackets; offset pedimented gable end rebuilt as projecting shingled gable bay distinct from the smaller central dormer. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 4.4 m / total 8.6 m from documented stories/form
and photo proportion. Wall/roof/accent palette and brick texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 84000529 (az6-1, separate critical judge, never sculptor)

Scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: front/veranda modelled on the short 9.5 m end of a 9.5x16.0 m block, whereas the documented 54x30 ft cottage has its full-width three-bay veranda and paired segmental-arch windows on the long north front — massing axis appears rotated 90 degrees
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Brick palette, pyramidal hip, veranda with posts/rail, dormers and two chimneys are present, and footprint area fits (152 vs 143.9 m2; Stanfill Cottage correctly excluded). But in render the veranda is a narrow end porch, the offset pedimented gable end is rendered as a second dormer, and dogtooth corbelling/stained-glass entry are not legible.

Regression/detail check: Windows regular arch rhythm, no complexity regression; silhouette dormers/chimneys present but gable-end detail misread as dormer. Footprint itself fits — problem is model orientation within it.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: dogtooth corbelling, imbricated shingles and stained-glass transom are modelled but not legible at render scale; rear addition/porches simplified
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Fixer dispute verified from nomination Section 7 text in cache: 'ca. 54 feet deep and 30 feet wide', three-bay porch 'across the width' of the north facade, and 'long (54 foot) west elevation has four segmentally arched windows' — prior judge axis reading was wrong, no 90-degree rotation warranted. Candidate render shows long west elevation with four regular segmental-arch windows, narrow full-width north veranda with paired panes flanking central door, pyramidal hip, central dormer distinct from offset pedimented gable bay, two chimneys. Brick palette correct; Stanfill Cottage correctly excluded.

Regression/detail check: Improvement vs stage-3, no regression: west window rhythm regular, dormer vs pedimented gable-end now distinct silhouette details, no invented dormer/chimney/signage.
