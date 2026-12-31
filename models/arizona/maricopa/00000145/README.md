---
nrhp_ref: '00000145'
name: Ross, John M., House
state: arizona
county: maricopa
city: Phoenix
address: 6722 N. Central Ave.
gers_id: 5e35322b-7419-4f16-9204-d0f381b78a6e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07506306
lat: 33.52656293
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000145
sculpt: sculpt.py
anchor:
  lon: -112.07506306
  lat: 33.52656293
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e5870096cb045cc0c77a0f3c63c34040d949d812cd045cc0f1f9bc3d63c34040afca2a11cd045cc05f27f56569c340406e7f78a7cc045cc05f27f56569c34040d9bfa1a6cc045cc0588c5f1d6cc3404049ff8128ce045cc0810b0d1f6cc34040debe5829ce045cc082fdd7b969c34040c0a21122cf045cc082fdd7b969c340405562e822cf045cc07e74eaca67c34040c0153f7ccf045cc07e74eaca67c3404054d5157dcf045cc0af94658863c340409c25b7dccf045cc0af94658863c3404030e58dddcf045cc00a0044b060c340407a47d796cb045cc0b701e9ac60c34040e5870096cb045cc0c77a0f3c63c34040
  bbox:
  - -112.0751871
  - 33.5263878
  - -112.0749259
  - 33.5267371
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 00000145 — Ross, John M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1929 Tudor Revival, L-plan 80.5ft frontage/93ft wing, red klinker brick, tufa trim, steep wood-shingle roof, dormers, 3 chimneys with pots, copper-hooded entry porch, 2-storey circular stair tower with conical roof at inner L. Photo 1 viewed.

## Match decision

Chosen GERS `5e35322b-7419-4f16-9204-d0f381b78a6e` v1, score 30.6, dist 9.4 m,
area 569.0 m², margin vs next listed candidate 2.7.
nearest 9.4m score30.6 west of Central Ave (6722 even/west side); east candidate across street rejected; L footprint 24x39m fits documented plan; assumptive identity_held.
Anchor = footprint ring vertex-mean (-112.07506306, 33.52656293), never the NRHP point
(-112.07489019499997, 33.526714930000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): flat panel openings + upper Tudor row; tower enlarged (r2.6, trim rings, 2 tower windows) and entry porch given gabled copper-hood roof, stouter posts, sidelights, steps. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 4.6 m / total 8.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.52, 0.27, 0.2, 1], roof [0.38, 0.3, 0.24, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture brick. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 00000145 Ross, John M., House

Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: assumptive identity and sparse bowtie openings; circular tower/entry porch read weakly at inner L
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

L-plan steep gables, conical stair tower, three documented chimneys, dormers and copper-hooded entry porch are present, but wings are simplified rectangular ranges and tower is squat/merged into the junction. Openings are regular in rhythm yet render as dark bowtie shards and are sparse for a Tudor Revival house. Palette scored from sculpt.py/README (renderer ignores wall texture): red klinker brick, brown wood-shingle roof, dark glass; tufa trim only as pale bands.

Regression/detail: no floating bbox openings over notches seen in front/opposite renders; no roofless range; bands are trim not accent-black; porch is attached but barely legible; dormers/chimneys are documented, no unevidenced signage. Footprint fit capped at 3: nearest/west-side assumptive match (score 30.6, 9.4 m), identity_held, not point-in.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: assumptive identity caps footprint at 3; simplified rectangular wings and squat tower still weak vs Tudor Revival photo
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Stage-5 flat panels read as regular rectangles on front/opposite (residual triangular shards are painter-sort artefacts on side walls, not bowtie fans); enlarged tower with trim rings/windows and gabled copper-hood entry porch with posts/sidelights are now legible in opposite view. Palette/texture from sculpt.py/README: red klinker brick (TEXTURE=brick), brown shingle roof, dark glass; renderer ignores texture. Regression/detail: no evidenced feature deleted vs stage-3, dormers/three chimneys retained, no unevidenced signage; identity_held assumptive match unchanged, so footprint cap and mean below bar remain.
