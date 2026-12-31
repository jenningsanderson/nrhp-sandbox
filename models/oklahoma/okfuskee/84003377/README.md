---
nrhp_ref: '84003377'
name: Okfuskee County Courthouse
state: oklahoma
county: okfuskee
city: Okemah
address: 209 North 3rd St.
gers_id: d30844c4-3d22-4183-a1a5-bc9be02fdd8d
overture_version: 4
status: finished
held_reason: null
lon: -96.3039351
lat: 35.43314822
eave_height_m: 8.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003377
sculpt: sculpt.py
anchor:
  lon: -96.3039351
  lat: 35.43314822
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f9c0e9b8751358c0fdf26ed16eb74140ba70d696701358c07a7077d66eb74140af4fef98701358c0533afd4575b74140b8ff6dbb751358c06b7ccb4175b74140f9c0e9b8751358c0fdf26ed16eb74140
  bbox:
  - -96.3040608
  - 35.4330694
  - -96.3037469
  - 35.4332664
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003377 — Okfuskee County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo viewed (SE corner, 1983): 1926 large approx-square faced-stone courthouse, stair-stepped 'wedding cake' three layered portions, fluted pilasters with Doric capitals between 1st/2nd floor bays, dentil/modillion cornice above 2nd floor, arched clerestory windows E/W upper, garlands/roping, attic balustraded parapet with trio of stone urns at each corner, recessed centered entrances each side framed by pilasters/frieze.

## Match decision

Chosen GERS `d30844c4-3d22-4183-a1a5-bc9be02fdd8d` v4, score 56.2, dist 8.8 m,
area 617.2 m², sources OpenStreetMap, Microsoft ML Buildings. named candidate score 56.2 dist 8.8m name-sim 1.00, margin 21.9 over 52.8m2 neighbour (rejected: too small); 28.4x21.7m.
Anchor = footprint ring vertex-mean (-96.30393510, 35.43314822), never the NRHP point
(-96.30413375099994, 35.43331874800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -11.4..17.1 m, v -8.7..13.1 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): prouder Doric pilasters with capitals, garland discs, south arched clerestory added, dentil row; pale mid-height slab band toned to wall. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 8.2 m / total 13.4 m from nomination form and photo
proportion. Palette WALL [0.85, 0.8, 0.7, 1] / ROOF [0.5, 0.48, 0.45, 1] / ACCENT [0.22, 0.24, 0.27, 1],
texture ashlar. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84003377 Okfuskee County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: fluted Doric pilasters, garlands and arched clerestory read thin; pale slab at mid-height distracts vs photo.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Wedding-cake layered stone mass, dentil cornice, balustraded parapet/urns and centered entrances present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: corner urns/balustrade present; windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Doric pilasters/garlands/clerestory now read; pale slab toned.
footprintProblem: none
