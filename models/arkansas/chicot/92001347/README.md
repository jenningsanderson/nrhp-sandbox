---
nrhp_ref: '92001347'
name: Landi, A., General Merchandise Building
state: arkansas
county: chicot
city: Grand Lake
address: AR 8
gers_id: 10489537-feae-47f7-bc67-317e4c436c3f
overture_version: 4
status: held
held_reason: 'identity held: assumptive nearest 24.8m'
lon: -91.2109615
lat: 33.092146
eave_height_m: 4.2
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001347
sculpt: sculpt.py
anchor:
  lon: -91.2109615
  lat: 33.092146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000018b5fb5580cd56c0e6762ff7c98b4040d7df12807fcd56c0e6762ff7c98b4040d7df12807fcd56c0df516342cc8b40400c21e7fd7fcd56c0df516342cc8b40400c21e7fd7fcd56c073672618ce8b40401781b1be81cd56c073672618ce8b40401781b1be81cd56c0e0b9f770c98b404018b5fb5580cd56c0e0b9f770c98b404018b5fb5580cd56c0e6762ff7c98b4040
  bbox:
  - -91.211044
  - 33.092085
  - -91.210907
  - 33.092227
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: assumptive nearest 24.8m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001347 — Landi, A., General Merchandise Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
c.1920 single-story detached wood-frame Plain Traditional commercial storefront on Highway 8, rectangular plan with attached wood shed to north, asphalt roof, novelty siding, brick piers, single brick chimney near center just north of gable ridge, east front wood parapet with raised center section (formerly stenciled store name), shed-roof porch on four paired wood-plank posts sheltering two central single-leaf entrances flanked by paired windows with three pair of transoms above, north shed central entrance, west two windows + central entrance, south two horizontal windows under cornice, north blank shed wall + one horizontal window.

## Match decision

Assumptive nearest: score 15.2, dist 24.8m (<=25m), area 174.8m2, margin 11.8 over next; size/plan (9.5x12.8m + north shed notch in outline) converges with store+shed description. identity_held.
Chosen GERS `10489537-feae-47f7-bc67-317e4c436c3f` v4, candidate score 15.2,
dist 24.8 m from its source record point, area 174.8 m²,
sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.2109615, 33.092146), never the NRHP point [-91.21070681499998, 33.091952640000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 9.5×12.8 m
   on footprint axes (u at -90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 4.2 m / total 6.1 m from nomination form and
story count. Wall [0.8, 0.76, 0.68, 1], roof [0.36, 0.34, 0.32, 1], accent [0.3, 0.3, 0.28, 1],
texture clapboard. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 92001347 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/92001347-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: identity is assumptive (nearest footprint at 24.8 m) and the attached north shed extends beyond the main outline, so placement of the shed is approximate
footprintProblem: none

## Critique

Single-story rectangular store with attached north shed, gable roof, raised-center front parapet, shed-roof porch on four paired plank posts, two central entrances flanked by paired windows with three transom pairs, west windows/door, south horizontal windows and central brick chimney all match Section 7 closely. Novelty-siding palette is plausible; stenciled store name correctly left blank. South side door is missing.

## Regression / detail check

Window regularity: paired windows and transoms regular. Silhouette: parapet/chimney correct, no invented dormer/signage lettering.
