---
nrhp_ref: '84000389'
name: Milligan House
state: arizona
county: coconino
city: Flagstaff
address: 323 W. Aspen
gers_id: 6e3115ab-1f12-4f92-88cc-a93347983d84
overture_version: 2
status: finished
held_reason: null
lon: -111.65308892857142
lat: 35.19961814285715
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000389
sculpt: sculpt.py
anchor:
  lon: -111.65308892857142
  lat: 35.19961814285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000001be61599cae95bc04664b37e8e9941402601c523cce95bc03a6e426b8f99414003e32a60cce95bc04c97b4988e994140d9d6aab8cce95bc0a6587f958d994140507dd6ebcce95bc00c9af1118c99414091836d1fcde95bc0fa48a5338b9941401b289595cbe95bc036c3b23e8a9941401be61599cae95bc04664b37e8e994140
  bbox:
  - -111.6531447
  - 35.1995314
  - -111.6529906
  - 35.1996893
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 84000389 — Milligan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.40 (see JUDGE.md).

## Evidence

Section 7 + Photos viewed: ca.1904 two-story vernacular Queen Anne brick house; north front with one-story NE arcaded corner porch (dual Romanesque arches, brick corner post), two-story bay windows north and west with tripartite 1/1 windows and shingled gable/hip caps, segmental-arch windows, sandstone sills/belt course, asphalt-shingle gable roof, brick chimneys east/north/southeast/west, one-story ca.1940 south addition.

## Match decision

Chosen GERS `6e3115ab-1f12-4f92-88cc-a93347983d84` v2, score 38.1, dist 1.9 m,
area 143.9 m², margin 17.9 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.65308892857142, 35.19961814285715), never the NRHP point (-111.65301263199996, 35.19956644500007).
Identity/held flags: awaiting independent judge; south addition simplified

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×12.5 m modelled block + south addition centred
   (OU,OV)=(1.5,0.0) in footprint frame, front (+v) azimuth 15°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): main shortened to 10.0x12.5m with attached 1-story ca.1940 south addition (shed roof); north/west two-story bays given tripartite regular 1/1 panes on the bay faces both floors under their shingled caps; NE arcaded porch given hip cap and thick brick corner/side piers so dual Romanesque arches read; 4th (north) brick chimney added. Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 6.6 m / total 9.8 m from documented stories/form
and photo proportion. Wall/roof/accent palette and brick texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 84000389 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: two-story north/west bays and NE arcaded corner porch are present only as plain boxes/flat cap and do not read as the documented tripartite bays with shingled caps and dual Romanesque arches; ca.1940 south addition absent and only 3 of 4 brick chimneys modelled
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Section 7/photos: 2-story brick Queen Anne, segmental-arch windows, sandstone belt/sills, gable roof. Model gets brick palette/texture, belt band, 2-story massing and footprint area (150 vs 143.9 m2) right, but render is a long plain gabled block; bay rhythm on front is sparse and porch arches are on a thin-walled appendage at the far corner.

Regression/detail check: Window regularity OK (regular rect/arch, no overlapping complexity); silhouette check: chimneys present but one short, no dormer/statue/signage invented. No regression vs stage-3 candidate judged.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: bay tripartite panes and NE dual Romanesque arches are present but still coarse at render scale, and the ca.1940 south addition's shed-roof form is inferred/simplified
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Stage-5 fix verified in candidate render vs stage-3: main block shortened, attached one-story south addition, north/west two-story bays with regular tripartite panes under shingled caps, NE porch hip cap with thick brick piers, fourth chimney. Brick palette/texture, sandstone belt, segmental-arch rhythm match Section 7/photos.

Regression/detail check: No regression vs stage-3: openings regularised, no overlapping complexity; silhouette chimneys/bay caps/porch cap documented, no invented dormer/statue/signage. Renderer diagonal panel seams/triangular pane shading are painter artifacts, not geometry.
