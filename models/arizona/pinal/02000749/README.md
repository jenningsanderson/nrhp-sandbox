---
nrhp_ref: 02000749
name: Building at 400 East Third Street
state: arizona
county: pinal
city: Casa Grande
address: 400 E. Third St.
gers_id: 38f6e168-a788-4dfc-87b8-cf0f8907b0c6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75006123
lat: 32.87656863
eave_height_m: 5.2
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000749
sculpt: sculpt.py
anchor:
  lon: -111.75006123
  lat: 32.87656863
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d7cba5a7feef5bc0e58fb3fa34704040b290ca5e00f05bc031b1f9b83670404041005fc001f05bc0f81a82e33270404058e36c3a02f05bc003dda85f337040406a93799a02f05bc0b7a1bd553270404077eb466900f05bc05ebe501b30704040d7cba5a7feef5bc0e58fb3fa34704040
  bbox:
  - -111.7501589
  - 32.8764681
  - -111.7499179
  - 32.87667
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000749 — Building at 400 East Third Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

400 East Third Street church: Romanesque Revival brick, rusticated concrete block base course, parapeted tower, front-gabled nave, arched openings, square entry porch/vestibule at southwest corner projecting past front with two brick arched entries and entry wall rising as parapet above porch gable, brick pilasters with molded caps, three attic vents. Photo: brick nave right, arched tower/porch left with arched belfry openings.

## Match decision

Chosen GERS `38f6e168-a788-4dfc-87b8-cf0f8907b0c6` v2, score 39.9, dist 0.1 m,
area 232.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 39.9, dist 0.1m, area 232.8m2; margin 14.1. Polygon decomposed nave + tower/porch wing at west end.
Next candidate: 0850f2f3-f94a-467b-a20c-4c83691eef49 score 25.8 dist 14.2 m area 202.7 m².
Identity: identity confident-ish (score>=34 with margin).
Anchor = footprint ring vertex-mean (-111.75006123, 32.87656863), never the NRHP point [-111.75013238099996, 32.87652133200004].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at 58.6°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Reoriented openings to front-gabled nave: three-bay short gable front with primary arched window, flanking arched windows, pediment suggestion and buttress-pilasters; nave side reduced to three-bay rhythm; replaced invented belfry arches with blind arcade row on crenellated tower parapet with concrete coping; porch side-gable and both arched entries with steps. Regression: base course/attic vents retained, no spire invented.

Palette WALL [0.5, 0.27, 0.2] texture brick, ROOF [0.32, 0.3, 0.28], ACCENT [0.15, 0.17, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 5.2 m / total 8.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000749 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: nave orientation is rotated: the long side is treated as the front with four arched windows, losing the front-gabled nave with parapet tower and three-bay front facade
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Romanesque Revival brick church: rusticated concrete base, parapeted tower, front-gabled nave, arched openings, square SW entry porch projecting past front with two brick arched entries, entry parapet, pilasters with caps, three attic vents, blind arcade on crenellated tower parapet. Model has tower block, arched entries/windows, base band, pilasters, vents and brick palette (render tan), but invents two large belfry arches instead of blind arcade, nave roof ridge runs along the long axis, and front-gable pediment/window relationship is lost. Footprint score 39.9, 0.1 m, identity plausible.

## Regression / detail check
Stage-3 base/pilasters/vents documented; belfry arches are detail invention. Windows regular arches; no spire/statue confusion, tower silhouette present but misrelated to nave.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/2.5/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: nave side openings are sparse triangular/bowtie shards, not the documented steel casement rhythm
footprintProblem: none

### Critique
Reorientation fixed: front-gabled nave with three-bay short front, primary/flanking arched windows, pediment suggestion, buttress-pilasters, parapet tower with blind arcade on crenellated parapet and concrete coping, square porch with both arched entries/steps, rusticated base course and attic vents. Brick palette correct. Side elevation and front bays still read thin in render.

### Regression / detail check
Regression vs stage-3: invented belfry arches replaced by documented blind arcade, base course/vents retained, no spire invented. Detail check: tower parapet/arcade legible, window regularity on nave side is the regression-risk area.
