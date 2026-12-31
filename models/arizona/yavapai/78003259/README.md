---
nrhp_ref: '78003259'
name: Wilder House
state: arizona
county: yavapai
city: Prescott
address: 346 S. Montezuma
gers_id: 1378a49c-eb89-423a-a561-052f89c0853c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46993946
lat: 34.53700222
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003259
sculpt: sculpt.py
anchor:
  lon: -112.46993946
  lat: 34.53700222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000050d2b2a4121e5cc028918ebcbd4441409c6626bd141e5cc0634d1bc4bd444140842458c1141e5cc0ac1ff69dba4441403890e4a8121e5cc071636996ba44414050d2b2a4121e5cc028918ebcbd444140
  bbox:
  - -112.4700168
  - 34.5369442
  - -112.4698879
  - 34.5370412
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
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

# 78003259 — Wilder House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity size-fit candidate at 28.3m; footprint area matches 30x44ft.

## Evidence (Section 7 read; Photos PDF viewed)

1891 Queen Anne 2-story frame, 30x44ft, asymmetrical massing off rectangular core, California redwood, rectangular bay windows, shingled surfaces, oriel windows, half-timbering, stained-glass transoms. Front photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `1378a49c-eb89-423a-a561-052f89c0853c` v2, score 11.7, dist 28.3 m,
area 124.6 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 401m2/25.4m rejected vs 30x44ft (123m2); chosen 124.6m2 at 28.3m by exact size convergence, score11.7.
Identity: identity_held: size-fit candidate at 28.3m; merged nearest rejected, neighbour risk flagged.
Anchor = footprint ring vertex-mean (-112.46993946, 34.53700222), never the NRHP point [-112.47030511399998, 34.537130156000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.9, 0.87, 0.8, 1] / roof [0.36, 0.3, 0.26, 1] / accent [0.3, 0.22, 0.16, 1], texture clapboard, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 5.8 m / total 8.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): deep rectangular bay glazed on three faces, bracketed oriel over entry, half-timber gable/upper panels, stained-glass transom bands over bay/entry.

## Judge reviews

# Independent judge — 78003259 Wilder House

Scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: rectangular bay/oriel windows, half-timbering and stained-glass transoms are only weakly suggested, so the eccentric Queen Anne front reads generic
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Asymmetrical cross-gabled mass off a rectangular core, small entry porch, bay projection and accent half-timber strips are present; footprint area 124.6 m2 matches 30x44 ft almost exactly despite 28.3 m identity risk. Openings are regular but bay glazing/oriel projection and shingled-surface variation are under-modelled. Redwood/shingle colour inferred from B&W.

Regression/detail check: Stage1->3 adds bay/porch/accent strips with regular windows; no regression. Silhouette check: no invented dormer/chimney; strengthen oriel/bay rather than adding ornament.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: pale clapboard palette underplays documented California redwood/shingled surfaces, and identity is a size-fit candidate at 28.3 m
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Deep rectangular bay glazed on three faces, bracketed oriel, half-timber gable/upper panels and stained-glass transom bands now make the eccentric Queen Anne front legible vs Section 7/photo; asymmetrical cross-gabled mass off rectangular core retained. Footprint area matches 30x44 ft, but placement identity remains flagged in README, so footprint is capped at 3.

Regression/detail check: Clear improvement over stage-3 weak bay/oriel; added detail is documented, openings stay regular, no invented dormer/chimney/signage. Bay glazing X-bracing in render is renderer triangulation, not irregular window shapes.
