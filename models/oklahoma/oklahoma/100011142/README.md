---
nrhp_ref: '100011142'
name: Rock House
state: oklahoma
county: oklahoma
city: Harrah
address: 20000 NE 23rd Street
gers_id: 0fda66d7-f42d-48ab-9f19-e99d2ad34f06
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix applied, awaiting re-judge; identity_held: footprint
  8.1 m from point; evidence_held: nomination not digitized; contributing features
  not modelled'
lon: -97.17649486
lat: 35.49258181
eave_height_m: 7.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011142
sculpt: sculpt.py
anchor:
  lon: -97.17649486
  lat: 35.49258181
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005774907c4a4b58c018a76b370bbf414075d256804a4b58c0355eba490cbf41403fbf94264a4b58c0895c154d0cbf414045db8c2e4a4b58c02201fe840ebf41407a617ce24a4b58c07c04487e0ebf4140631faee64a4b58c02ea97fb50fbf4140f72004e44b4b58c0c86d45ac0fbf4140a422a9e04b4b58c070287cb60ebf4140fc7e7be84c4b58c0762d6bac0ebf414014c149e44c4b58c0ff44c07c0dbf4140f61acc704d4b58c082c7b7770dbf4140f0fed3684d4b58c01eac5a2d0bbf41405cfd7d6b4c4b58c018a76b370bbf414009ff22684c4b58c0fb1d2f490abf41409e65715a4b4b58c0f51840530abf41402704615d4b4b58c0482b082f0bbf41405774907c4a4b58c018a76b370bbf4140
  bbox:
  - -97.1766016
  - 35.4925014
  - -97.1764008
  - 35.4926669
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality
    noted, iteration continues; stage-5 fix applied, awaiting re-judge; identity_held:
    footprint 8.1 m from point; evidence_held: nomination not digitized; contributing
    features not modelled'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011142 — Rock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting separate re-judge.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: Frank and Lillian Primm Rock House designed/built 1930-1942, Tudor Revival adapted with native fieldstone, with contributing garage apartment, lake and rock garden; main house completed 1942. Steep gables inferred. Mapillary not used.

## Match decision

Chosen GERS `0fda66d7-f42d-48ab-9f19-e99d2ad34f06` v4, score 31.9, margin 31.9 over next coordinator candidate, dist 8.1 m, area 227.4 m2, Overture name
null, sources ["Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.17649486, 35.49258181), never the NRHP point
([-97.17631199999994, 35.492585000000076]). Identity/evidence flags: identity_held: footprint 8.1 m from point; evidence_held: nomination not digitized; contributing features not modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.3 x 16.3 m frame at 1.3 degrees
   (footprint fill 0.69), roof/massing form `rockhouse` from the evidence above.
2. Openings/features: 5-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.58, 0.52, 0.44, 1], roof [0.34, 0.32, 0.31, 1], accent [0.72, 0.66, 0.55, 1], texture `stone`.
Heights eave 7.5 m / total 11.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Stage-5 fix: front cross-gable wing on the footprint protrusion (generic dormer/tower and chimney removed), grouped Tudor casements, darker variegated fieldstone front with proud stone blocks. Palette wall darkened to [0.45, 0.38, 0.3, 1]. Still HELD: nomination not digitized, contributing garage apartment/lake/rock garden not modelled; awaiting separate re-judge.

## Judge reviews

# Judge — 100011142 Rock House

Independent judge (separate from sculptor), cache-ok7-4. Evidence checked: sculptor README/sculpt.py and candidate render; NPS Text/Photos PDFs in cache are 2.0K not-digitized placeholders, so no nomination Section 7 or photos were available. Substitute evidence only: 1930-1942 Tudor Revival in native fieldstone, steep gables inferred; contributing garage apartment/lake/rock garden not modelled.

Scores: 2/2/2/2/3 = 2.2
Verdict: HELD
Largest discrepancy: A generic tan gabled block with a small dormer/tower and chimney stands in for a native-fieldstone Tudor Revival house; fieldstone character, steep-gable composition, and bay rhythm are inferred without digitized nomination or photo evidence.
footprintProblem: complex

Critique: Massing/roof 2 — gable massing plausible, but square 16.3x16.3 m frame (fill 0.69) simplifies the irregular footprint and roof intersections read awkwardly in render. Openings/bays 2 — sparse regular windows, arched entry/gable window unverified. Features 2 — chimney/dormer generic; contributing features absent. Materials/color 2 — flat tan stone texture does not convey native fieldstone. Footprint fit 3 — 227.4 m2 footprint 8.1 m from point is plausible in size/position, though identity_held and score 31.9 keep confidence limited.
Regression/detail check: Windows are regular but too sparse/generic; silhouette dormer/tower and chimney are unverified detail, no signage. Fix needs nomination/photos or imagery to verify gables, stone, entry, and contributing resources.

## Re-judge (stage-5, separate judge)
Evidence/render checked: README stage-5 note, candidate.gltf (= rounds/stage-5.gltf, hash-verified) isometric render, prior JUDGE critique. Wall texture is ignored by the render pipeline, so materials scored from palette/code plus render.
Final scores: 2.5/2/2.5/2.5/3 = 2.5
Verdict: HELD
Largest discrepancy: Cross-gable wing and darker fieldstone improve the Tudor read, but gables/bays/entry remain inferred without digitized nomination/photos, the wing front is largely blank, and contributing garage apartment/lake/rock garden are absent.
footprintProblem: complex
Critique: Massing 2.5 — front cross-gable on footprint protrusion, generic dormer/tower/chimney removed. Openings 2 — grouped casements visible, sparse elsewhere. Features 2.5 — stone blocks/plinth added. Materials 2.5 — darker variegated fieldstone palette, texture not legible in render. Footprint 3 — 227.4 m2, 8.1 m from point, plausible.
Regression/detail check: No new unverified complexity beyond the stage-5 fix; window regularity/silhouette checked in render as noted above. HELD retained — below pass bar (mean>=3.5, none<3, footprint>=3) and/or evidence/identity flags unresolved; ship held with honest scores.
