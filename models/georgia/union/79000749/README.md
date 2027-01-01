---
nrhp_ref: '79000749'
name: Walasi-Yi Inn
state: georgia
county: union
city: Blairsville
address: S of Blairsville on U.S. 129
gers_id: 60f1e2d9-173b-4a14-a509-36d68b7e81ac
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.91769318749999
lat: 34.735081225
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000749
sculpt: sculpt.py
anchor:
  lon: -83.91769318749999
  lat: 34.735081225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000db3bfe66bdfa54c06c3eae0d155e4140f21e0ce1bdfa54c09e3017a7105e4140f355f2b1bbfa54c03f428303105e414047ca1649bbfa54c0555e3ccd135e4140cb9afd26b9fa54c01085e0021a5e41401261681ab9fa54c0df6465451e5e41409a3b9fa6bbfa54c0d35a87591e5e4140a6738fb6bbfa54c0edc8a2fa185e4140db3bfe66bdfa54c06c3eae0d155e4140
  bbox:
  - -83.9178393
  - 34.7348637
  - -83.9175478
  - 34.7353012
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000749 — Walasi-Yi Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 3/3/3/4/2 = 3.00 HELD, footprintProblem too-big (merged 632.1 m2).

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1934-38 CCC one-story native-stone inn straddling Neel's Gap, Appalachian Trail between two sections; west primary facade, stone steps, entrance double doors flanked by two small windows, flagstone terrace, three double glass doors with transoms to terrace, large bay window to southern view, two large rear stone chimneys, kitchen/restroom rear windows; northern lodging section (stone-veneered former tea room) connected by covered walkway, main floor lounge+4 bedrooms over basement bedrooms with north stone terrace (Photos 1-5 viewed).

## Match decision

Chosen GERS `60f1e2d9-173b-4a14-a509-36d68b7e81ac` v1, score 44.0, dist 11.5 m,
area 632.1 m², sources OpenStreetMap. score 44.0, dist 11.5m, name-sim 0.62 'Walasi-Yi Interpretive Center', sole candidate; bent 49.2m outline spans both sections + walkway/terrace, area 632m2 is merged/oversize vs roofed area. Identity high, footprint merged.
Anchor = footprint ring vertex-mean (-83.91769318749999, 34.735081225), never the NRHP point
(-83.91742380199997, 34.735211863000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower details as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 3/3/3/4/2 = 3.00 HELD, footprintProblem too-big (merged 632.1 m2). Largest discrepancy: bent merged footprint; walkway a thin slab on posts between detached blocks, terraces thin.
5. Fix (stage-5, = candidate): walkway widened/thickened with stone floor slab and paired posts; terraces thickened 0.35->0.7 m with step stone; merged-footprint fit remains capped (too-big, unchanged). Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 3.4 m / total 7.6 m from nomination form and photo
proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.48, 0.42, 1], ROOF [0.3, 0.27, 0.24, 1],
texture ashlar. Gaps/inference: Footprint merges both sections, covered walkway and terrace into one bent polygon; model places two stone blocks + diagonal walkway inside it, leaving terrace gaps. Roof material not stated in nomination (dark shingle from photos). North block height includes basement level on slope.
Unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — georgia/union/79000749

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga14 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: bent footprint merges both stone sections, covered walkway and terraces into one 632.1 m2 polygon, and the model exaggerates the gap so the walkway reads as a thin slab on posts between two detached blocks
footprintProblem: too-big

Section 7 + Photos 1-5 viewed. Native-stone south craft-shop block with west entrance double doors flanked by small windows, three double glass doors to the flagstone terrace, large south bay window, two large rear stone chimneys, north lodging block over basement level, and covered walkway between sections are all present in kind. Openings follow the documented rhythm but are sparse in render; terraces are thin slabs and stone steps are minimal. Ashlar stone/dark shingle palette correct. Identity is high (name-similar sole candidate) but footprint fit is 2: the polygon is merged/oversize versus roofed area, so the model cannot be footprint-true.
Regression/detail check: windows regular, chimneys present and large as documented, bay window correct silhouette, no signage invented. Fix-round note: tighten block spacing/walkway roof to the bent outline and thicken terraces/steps.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga14 Section 7 and Photos 1-5, rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: bent footprint merges both stone sections, covered walkway and terraces into one 632.1 m2 polygon, and the model gap still reads as two detached blocks joined by a thin walkway slab
footprintProblem: too-big

Stage-5 fix partially verified: walkway is widened/thickened with stone floor slab and paired posts, terraces thickened with step stone. Native-stone craft-shop block, west entrance, terrace glass doors, large bay window, two rear stone chimneys, north lodging block over basement and covered walkway are present in kind; openings follow the documented rhythm but are sparse in render and stone steps minimal. Ashlar stone/dark shingle palette correct. Identity high (name-similar sole candidate) but footprint fit stays 2: merged/oversize polygon versus roofed area, so the model cannot be footprint-true.
Regression/detail check: windows regular, chimneys large as documented, bay-window silhouette correct, no signage invented; no regression vs stage-3.
