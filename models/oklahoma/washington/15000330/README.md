---
nrhp_ref: '15000330'
name: Comer, C.A., House
state: oklahoma
county: washington
city: Dewey
address: 1316 North Creek
gers_id: 3d604460-f95f-4d11-9018-a698fe2f048f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, text-only
lon: -95.93309096
lat: 36.80539726
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000330
sculpt: sculpt.py
anchor:
  lon: -95.93309096
  lat: 36.80539726
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009c02f456b8fb57c0cfdd095119674240134dfb41b8fb57c09176ed1c14674240025b6fe5b6fb57c0732f302b146742408b1068fab6fb57c0b2964c5f196742409c02f456b8fb57c0cfdd095119674240
  bbox:
  - -95.9331262
  - 36.8053013
  - -95.9330381
  - 36.8054618
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, text-only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000330 — Comer, C.A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1957 Bruce Goff C.A. Comer House: one-story gable-front irregular plan, wood frame brick walls+vertical wood siding, clerestory window, cantilevered beams from facade supported by cables above roof suspending carport, recessed central west entry double doors zigzag glass, brick walls flanking, projecting triangular wood-panel forms N/S with narrow glass. Section 7 read; Photos PDF placeholder - text-only.

## Match decision

Chosen GERS `3d604460-f95f-4d11-9018-a698fe2f048f` v4, score 19.3, dist 20.7 m,
area 130.1 m², Overture height 2.694704532623291, sources ['Microsoft ML Buildings'].
REJECTED cand0 37.7m2 tiny fragment at point; chosen cand1 score 19.3 dist 20.7m area 130.1 long N-S - identity_held. Anchor = footprint ring vertex-mean (-95.93309096, 36.80539726), never the NRHP point [-95.93311099999994, 36.805648000000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.9×17.7 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): deep cantilever beams with stepped suspension cables, west clerestory band, glazed triangular N/S forms, zigzag entry glass; spurious chimney removed. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 3.6 m / total 5.2 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 15000330 Comer, C.A., House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 2.5/2.5/2/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: text-only identity_held; signature cantilevered beams/cables suspending carport, clerestory and triangular N/S glass forms barely read.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-story gable-front brick/wood mass and recessed entry approximated on long footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: carport support thin; zigzag glass absent, no spurious chimney detail; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: text-only identity_held unchanged; cantilever beams/cables/clerestory/triangular glass now present, spurious chimney removed.
footprintProblem: none
