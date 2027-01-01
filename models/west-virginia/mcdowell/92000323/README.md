---
nrhp_ref: '92000323'
name: Algoma Coal and Coke Company Store
state: west-virginia
county: mcdowell
city: Algoma
address: Co. Rt. 17
gers_id: 91b6bd74-bbdb-489a-8d6b-8d600af36e1f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.42639700000001
lat: 37.41945403333333
eave_height_m: 8.8
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000323
anchor:
  lon: -81.42639700000001
  lat: 37.41945403333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009305a799495b54c05a80b6d5acb54240b3b794f3455b54c0aa66310cb3b54240f3f972b0485b54c06de0b31ab7b54240262c3b0e4d5b54c041d653abafb542401596d3f94b5b54c089a2f611aeb54240c2b11d424b5b54c065c6db4aafb542409305a799495b54c05a80b6d5acb54240
  bbox:
  - -81.4265781
  - 37.419337
  - -81.4261445
  - 37.4196504
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000323 — Algoma Coal and Coke Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): Palette swapped to the documented materials: glazed yellow tile walls with evenly spaced horizontal red brick bands top to bottom as the only decoration, concrete foundation; invented columned porch/platform removed in favour of the documented overhang between the projecting end bays (company name formerly on it absent, lettering not modelled); parapet raised to the 9.7 m total height; delivery entrance, elevator projection and short two-story side wing added on the southwest side; generic side/rear window grids reduced. Oversize/merged footprint still flagged. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

1930s two-story brick company store, flat roof, rectangular plan with facade recessed between projecting end bays, perfectly symmetrical six-bay facade, triple windows both levels in end bays, paired center windows second floor, large multipaned display windows flanking double-door entrance first floor, red brick bands evenly spaced, concrete foundation, large porch/platform. Section 7 + Photos viewed (symmetrical brick facade, recessed center).


## Match decision

Top candidate score 90.0, point-in-footprint, 624.0 m2 oversize vs six-bay store; footprint likely merged with platform/side massing. Accepted, flagged merged/oversize, model sized to documented facade.
Anchor = footprint ring vertex-mean (-81.42639700000001, 37.41945403333333),
never the NRHP point [-81.42632678199999, 37.41951009700006]. Footprint 624.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Footprint problem: merged/oversize: 624 m2 footprint larger than six-bay store.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.8 m, total 9.7 m. Eave 8.8 m / total 9.7 m parapet from two-story store photo; Overture height 5.46 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 92000323 Algoma Coal and Coke Company Store

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (1930s two-story flat-roof store, rectangular plan with facade recessed between projecting end bays, perfectly symmetrical six-bay facade, triple windows both levels in end bays, paired center windows above large multipaned display windows flanking double-door entrance, overhang between end bays, glazed yellow tile walls with evenly spaced horizontal red brick bands as the only decoration, concrete foundation, delivery entrance/elevator and short two-story side wing); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Recessed centre between projecting end bays and flat roof present, but a columned porch/platform is invented where only an overhang is documented, the side wing is absent, and parapet height is not reached. |
| Openings/bays | 3.5 | Symmetrical end-bay triples, paired centre windows, display windows and double door are the right facade; side/rear 4x2 grids are generic invention. |
| Features | 3.0 | Horizontal bands and blank centre panel present; delivery entrance, elevator and two-story side wing absent. |
| Materials/color | 2.0 | Palette is inverted: documented glazed yellow tile walls with red brick bands are modelled as red brick walls with cream bands. |
| Footprint fit | 2.5 | Point-in-footprint score 90, but the 624.0 m2 footprint is oversize/merged against the modelled six-bay store. |

Final scores: 3.0/3.5/3.0/2.0/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Materials are inverted — yellow glazed tile with red brick bands became a red brick building with pale bands, losing the store's only decoration.
footprintProblem: too-big

Specific fix instructions:
- Swap the palette: glazed yellow tile walls, evenly spaced red brick horizontal bands, concrete foundation.
- Remove porch columns/platform in favour of the documented overhang between end bays; add delivery entrance/elevator and short two-story side wing or flag them.
- Raise parapet to documented total height and reduce generic side/rear window invention.
- Regression/detail pass: six-bay symmetry regular, flat-roof silhouette correct, no spire/statue-type error; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Recessed centre, projecting end bays, flat roof, overhang (porch removed), side wing and raised parapet correct. |
| Openings/bays | 3.5 | Symmetrical six-bay facade with end triples, paired centre and display windows; side/rear invention reduced. |
| Features | 3.5 | Delivery entrance, elevator projection and side wing added; former overhang name absent. |
| Materials/color | 4.0 | Glazed yellow tile walls with evenly spaced red brick bands and concrete foundation now correct. |
| Footprint fit | 2.5 | 624.0 m2 footprint remains oversize/merged against modelled six-bay store. |

Final scores: 3.5/3.5/3.5/4.0/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Oversize merged footprint remains unresolved despite corrected palette and massing.
footprintProblem: too-big

Specific fix instructions:
- Resolve/split the merged oversize footprint or document why modelled volumes cover it; strengthen the largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
