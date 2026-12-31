---
nrhp_ref: '87000737'
name: Briscoe, Benjamin E., House
state: arizona
county: cochise
city: Willcox
address: 358 N. Bowie
gers_id: fd36c8d6-2f96-40d6-93f4-79a89f0b9c97
overture_version: 2
status: held
held_reason: 'identity_held: L-plan shape convergence between two near footprints,
  score 29.0'
lon: -109.83917181
lat: 32.25778345
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000737
sculpt: sculpt.py
anchor:
  lon: -109.83917181
  lat: 32.25778345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000056a41d92b5755bc0b81ff0c000214040382cb242b6755bc0a0dd21c5002140407f092648b6755bc096dfb3bffd20404032fc4c62b5755bc01962abbafd204040f13ad164b5755bc02cd3d457fc204040b0ad9ffeb3755bc0f0164850fc2040405caf44fbb3755bc00781f0fcfd204040b6114f76b3755bc0b48295f9fd2040400f15996fb3755bc094b99e8d012140402c257090b5755bc0b8335d990121404056a41d92b5755bc0b81ff0c000214040
  bbox:
  - -109.8392506
  - 32.2577
  - -109.8390769
  - 32.2578613
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: L-plan shape convergence between two near footprints,
    score 29.0'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000737 — Briscoe, Benjamin E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Ca.1898 Craftsman Bungalow, wood frame clapboard, documented 40x60ft, L-plan in sketch, cross-gable roofs (gable-front wing + side wing, not single gable), recessed platform verandah with closed rail/wood piers, central recessed entry, left wing added ca.1920, chimney visible in photo. Inventory form + photo (Text not digitized; Photos fetched cache-first).

## Match decision

Chosen GERS `fd36c8d6-2f96-40d6-93f4-79a89f0b9c97` v2, score 29.0, dist 11.0 m,
area 234.6 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Two near footprints; L-shaped 11-point 234.6m2 footprint 11.0m chosen over rectangular 188.9m2 at 10.4m by L-plan sketch + 40x60ft size convergence. Score 29.0, identity_held.
Anchor = footprint ring vertex-mean (-109.83917181, 32.25778345), never the NRHP point
(-109.83930778099995, 32.25792216600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 17.7×16.2 m on footprint axes
   (u at 89.3°, offset (-0.3,-0.7) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): recessed verandah deepened with piers/bases, closed rail and lower roof; paired/regular clapboard openings added on modelled front/side walls; cross-gable roofs unchanged. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 3.6 m / total 6.4 m from nomination form and photo proportion.
Wall [0.91, 0.88, 0.8, 1], roof [0.44, 0.4, 0.36, 1], accent [0.5, 0.44, 0.36, 1], texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 87000737 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: recessed verandah and clapboard opening rhythm are weak; roofs dominate the L-plan bungalow
footprintProblem: none

## Critique
L-plan cross-gable massing (gable-front + side wing), recessed verandah, chimney and pale clapboard palette match sketch/photo; L-shaped footprint chosen by shape/size convergence, identity held. Gable window present, other openings sparse, closed rail/piers simplified.

## Regression/detail check
Cross-gable silhouette and chimney documented, windows regular; no invented dormers. Detail gap is verandah legibility.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: cross-gable roofs still dominate the L-plan bungalow and clapboard opening rhythm is sparse on side walls
footprintProblem: none

### Critique
L-plan cross-gable massing, deepened recessed verandah with piers/bases, closed rail and lower verandah roof, paired/regular openings, chimney and pale clapboard palette match inventory photo/sketch and documented 40x60ft. Identity rests on L-plan shape convergence between near footprints.

### Regression/detail check
Verandah/opening changes are evidence-based, no regression; windows regular, chimney present, no signage/dormer issue.
