---
nrhp_ref: '75000352'
name: Bonelli House
state: arizona
county: mohave
city: Kingman
address: Spring and 5th Sts.
gers_id: d102372a-64bd-4f57-9fd0-60366c46545f
overture_version: 2
status: finished
held_reason: null
lon: -114.05136938
lat: 35.19131422
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000352
sculpt: sculpt.py
anchor:
  lon: -114.05136938
  lat: 35.19131422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000058ab764d48835cc0959460167f984140457cccac4a835cc018a18e7d7f98414098d64bf84a835cc0a96d1ee27a984140e1a58a9848835cc092a1197a7a98414058ab764d48835cc0959460167f984140
  bbox:
  - -114.0514508
  - 35.1912377
  - -114.051288
  - 35.1913907
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 75000352 — Bonelli House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1916 two-story tufa-stone house, concrete foundation, 10ft ceilings, hipped roof with hip dormers, 6ft veranda/galerie on three sides supported by 8x8 wood pillars (first+second story porches), 1/1 wood double-hung, central entries north+east facades both stories, carefully built stove chimneys. Photos 1+3 viewed (east/south).

## Match decision

Chosen GERS `d102372a-64bd-4f57-9fd0-60366c46545f` v2, score 46.3, dist 18.7 m,
area 207.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Named 'Bonelli House' candidate score46.3 dist18.7m area207.1m2 name-sim1.00; nearer 420.6m2 Mohave County Health Building explicitly rejected (name/size).
Anchor = footprint ring vertex-mean (-114.05136938, 35.19131422), never the NRHP point
(-114.05112755699997, 35.19115400000004). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.6×13.3 m block on footprint axes (u at 84.0°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): three-sided two-story veranda completed with decks, 8x8 pillars and railings on front and both sides at both levels (no longer floating slabs), 1/1 rhythm behind it. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 6.6 m / total 9.0 m from form stories + photo proportion.
Palette wall [0.66, 0.6, 0.5, 1] / roof [0.4, 0.36, 0.33, 1] / accent [0.3, 0.26, 0.22, 1], texture stone, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 75000352 Bonelli House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: three-sided two-story veranda/galerie is reduced to floating slabs on one side
footprintProblem: none

## Critique
Hip roof, hip dormers, chimneys and named-footprint identity are good; tufa stone reads plain and 1/1 window rhythm is sparse. The defining 6 ft veranda on three sides with 8x8 pillars at both stories is the largest loss — slabs without a full post/railing system look like a regression in the render.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: tufa stone reads plain and 1/1 rhythm behind the veranda is sparse
footprintProblem: none

### Critique
Three-sided two-story veranda is now completed with decks, pillars and railings at both levels on front and both sides, replacing floating slabs; hip roof, hip dormers and chimneys retain the named-footprint house identity from the photos. Materials remain flat.

### Regression / detail check
Vs stage-3: major improvement, no window regression; veranda posts/rails are documented, not added ornament. Silhouette check: dormers/chimneys correct in kind, no spire/statue-type error.
