---
nrhp_ref: '10001180'
name: Travertine Nature Center
state: oklahoma
county: murray
city: Sulphur
address: E of SHWY 177
gers_id: 632baa03-cf7f-4962-bf60-d939bac83048
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (name match, point 74.8m off);
  irregular plan approximated as two wings
lon: -96.94934109
lat: 34.50398091
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001180
sculpt: sculpt.py
anchor:
  lon: -96.94934109
  lat: 34.50398091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000d76839d0c33c58c0f2cc70a88440414017bf8465c73c58c0542f09617f404140248a7f8ec53c58c002e1f9fb7b40414095d233bdc43c58c0f646ad307d404140133ccfe9c33c58c0320972ab7b404140b47ee9a3c23c58c055d91c8c7d4041403e682c50c13c58c09d91521a7b404140b68a598abf3c58c0fb03e5b67d404140d2b139bdc13c58c029be90c48140414092866412bf3c58c03f085cb2854041400384c597bf3c58c0974d25a88640414075fd2724be3c58c0a83c15cb884041405d14e236bf3c58c0d13fc1c58a404140929735b1c03c58c03196e99788404140083e61e4c03c58c04f67ddf588404140d76839d0c33c58c0f2cc70a884404140
  bbox:
  - -96.9496702
  - 34.5037568
  - -96.9491053
  - 34.504235
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (name match, point 74.8m off);
    irregular plan approximated as two wings
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001180 — Travertine Nature Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized but nomination Text PDF embeds 2010 photos (viewed pp.42-46): 1968-69 Park Service Modern/Wrightian one-story irregular sandstone+wood, low-pitched metal-shingle cross-gabled roof broad overhangs, oversize rectangular stone chimney on facade, full-width front porch, full-height/ribbon/clerestory windows, double glazed slab doors, straddles Travertine Creek under arched north end, tall stone restroom screen wall. Irregular footprint approximated as two overlapping wings in 55deg frame.

## Match decision

Chosen GERS `632baa03-cf7f-4962-bf60-d939bac83048` v2, score 25.0, dist 74.8 m,
area 1147.1 m², sources OpenStreetMap, Microsoft ML Buildings. exact-name candidate score 25 (name-sim 1.00) dist 74.8m from NRHP point, only other candidate 220m/35m2 rejected; identity by name, identity_held flag; area 1147m2 irregular.
Anchor = footprint ring vertex-mean (-96.94934109, 34.50398091), never the NRHP point
(-96.95035995699999, 34.504248361000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 55°,
   u -28.0..32.0 m, v -19.0..18.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): enlarged oversize chimney with cap, creek-arch piers + prouder arch, taller capped screen wall, clerestory band, thicker porch columns. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 3.7 m / total 6.0 m from nomination form and photo
proportion. Palette WALL [0.72, 0.6, 0.46, 1] / ROOF [0.42, 0.36, 0.3, 1] / ACCENT [0.25, 0.3, 0.32, 1],
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 10001180 Travertine Nature Center
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity_held name match 74.8m off point; irregular plan as two wings, creek arch, restroom screen wall and oversize chimney weak.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-story sandstone/wood, low cross-gables, broad overhangs, porch and ribbon/clerestory windows approximated. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimney present but underscaled; no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held name match 74.8 m off point unchanged; chimney/creek arch/screen wall improved.
footprintProblem: complex
