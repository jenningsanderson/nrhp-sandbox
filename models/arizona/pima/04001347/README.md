---
nrhp_ref: '04001347'
name: St. Philip's in the Hills Episcopal Church
state: arizona
county: pima
city: Tucson
address: 4440 N. Campbell Ave.
gers_id: 4c57bd5a-7cfa-4642-bbf3-b056d64a7930
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: NRHP point offset ~156m north of named merged
  complex footprint'
lon: -110.943288
lat: 32.28806498
eave_height_m: 7.0
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001347
sculpt: sculpt.py
anchor:
  lon: -110.943288
  lat: 32.28806498
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000dc6d72535ebc5bc0322e6695e3244040e860472d5ebc5bc037f9d280e6244040fffb9d375fbc5bc0f56569a7e6244040f3f1bf4b5fbc5bc08b2b781be5244040217e593563bc5bc0492245aee524404026c8636163bc5bc045cda156e22440407b87dba161bc5bc0ec6d3315e2244040573b2fba61bc5bc0461b9139e0244040b080f8af62bc5bc04649a35de0244040a4761ac462bc5bc0d509c3dbde24404073d53c4764bc5bc0c92df713df24404061dd787764bc5bc0f500cc6bdb244040da5e663362bc5bc03d6b1217db244040bc17a94162bc5bc025b9b2fad9244040175575455fbc5bc0d230218bd9244040172763215fbc5bc0ef0f4a4edc24404054d856fd5bbc5bc0f58a02d8db24404030a3b3275cbc5bc008a63fa0d82440404523e9e456bc5bc068c81ddbd72440405d09939856bc5bc0715ef7b1dd24404092bd947057bc5bc0f40e01d1dd24404050e50f6157bc5bc0ed79a3fbde24404090dc9a745bbc5bc0bdad4f94df244040a0f600825ebc5bc064343c07e0244040dc6d72535ebc5bc0322e6695e3244040
  bbox:
  - -110.943632
  - 32.2878374
  - -110.9427854
  - 32.288289
publishable: false
footprint_problem: complex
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: NRHP point offset ~156m north of named
    merged complex footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001347 — St. Philip's in the Hills Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1936-57 Joesler Spanish Colonial/Mission Revival basilica church: plastered adobe walls, clay-tile roof, south facade 5ft-thick adobe with deeply recessed Roman-arch portal/carved cedar doors, circular stained-glass window, brick-topped parapet rising in 3 steps to belfry with arch/wrought-iron cross, narrow vertical windows, west transept chapel, east/south Solomonic-column arcade with red tile roof around cloister patios. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `4c57bd5a-7cfa-4642-bbf3-b056d64a7930` v3, score 25.0, dist 155.9 m,
area 1950.2 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name "St. Philip's in the Hills Episcopal Church".
identity reassigned by exact name: chosen 'St. Philip's in the Hills Episcopal Church' 155.9m from NRHP point, area 1950.2m2, bbox 80x50m (church+additions+cloisters); no nearer candidate. identity_held: NRHP point offset ~156m north of named footprint; modelled church/transept/arcade shrunk within merged complex footprint.
Anchor = footprint ring vertex-mean (-110.94328800, 32.28806498), never the NRHP point
(-110.94409549499994, 32.289592654000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 34×44 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.94, 0.9, 0.82, 1], roof [0.62, 0.32, 0.2, 1], accent [0.3, 0.22, 0.18, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 7.0 m /
total 11.5 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 3/3/2/4/2=2.80 HELD): detached floating window shards eliminated -- nave windows now sit on the actual nave walls (x=+-8; west windows clear of the transept) instead of the 34 m frame edges. South facade rebuilt as a thick stepped parapet wall rising in three steps (7.3/8.3/9.7 m) with brick caps to a legible belfry (arched opening, tile cap, larger wrought-iron cross, total 13.3 m); recessed portal with side cheeks and tile hood, larger circular stained-glass window, asymmetric narrow facade windows per text (clerestory left, nave-level right); arcade columns stouter with beam. Accent darkened to dark stained glass. Regression vs stage 3: nave/transept/arcade massing and plaster/tile palette kept, no invented dormers. Palette wall plaster, roof clay tile/brick caps, accent dark glass/cross, trim arcade.

## Judge reviews

# Judge review — 04001347 St. Philip's in the Hills Episcopal Church (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: detached floating window shards hang in mid-air beside the nave (side-window segments placed on the wrong frame) and the stepped south parapet/belfry with cross barely reads against the exposed nave roof.
footprintProblem: complex

Critique: Nave, west transept and east Solomonic arcade with tile shed roof are present and plaster/clay-tile palette is apt; circular window and arched portal are coded. But the photo's defining south facade — thick stepped parapet wall, round window, small belfry and cross — is not the silhouette the model presents, and the floating shards are a clear defect. Footprint is the merged 80x50 m church/additions/cloister complex (exact name, point ~156 m north, identity_held); model shrunk within it.

Regression/detail check: Regression/detail check fails: regular nave windows are offset into detached shards, cross is a tiny column/bar, arcade columns read as posts; no invented dormers.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: stepped south parapet/belfry/cross, though now present, is small against the dominant exposed clay-tile nave roof and the circular window/portal read weakly
footprintProblem: complex

Critique: Stage-5 fix verified: detached floating window shards eliminated, nave windows sit on nave walls; thick stepped south parapet (three steps, brick caps) to legible belfry with arched opening, tile cap and larger cross; recessed portal, larger circular stained-glass window, asymmetric facade windows, stouter Solomonic arcade with tile shed roof. Plaster/clay-tile palette apt. Footprint is merged 80x50 m church/additions/cloister complex, model shrunk within it, footprint capped at 2.

Regression/detail check: Regression vs stage 3: nave/transept/arcade massing and palette kept, floating-shard defect removed; detail check: cross/belfry present, arcade columns still post-like, no invented dormers.
