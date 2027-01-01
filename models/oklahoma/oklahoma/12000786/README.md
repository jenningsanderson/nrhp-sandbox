---
nrhp_ref: '12000786'
name: Mayfair, The
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1315 N. Broadway Pl.
gers_id: a2898dda-7c7e-4d42-ae24-e73f6857b405
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix applied, awaiting re-judge; identity_held: NRHP
  point displaced; address-block footprint selected by size/form'
lon: -97.5150347
lat: 35.48182556
eave_height_m: 13.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000786
sculpt: sculpt.py
anchor:
  lon: -97.5150347
  lat: 35.48182556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b67d3441f96058c0dc2a8881aebd4140a4575e4df96058c0bbd6dea7aabd4140dc6223b5f56058c020e4068daabd4140f3a4f1b0f56058c056e35b0eaabd414047ee9f5df46058c008eaef00aabd414089981249f46058c0b80ceebdaebd41403bde89fef56058c0714683caaebd41400b5aed06f66058c09b3bfa5faebd4140b67d3441f96058c0dc2a8881aebd4140
  bbox:
  - -97.5152162
  - 35.4817506
  - -97.51491
  - 35.4818967
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; stage-5 fix applied, awaiting re-judge; identity_held:
    NRHP point displaced; address-block footprint selected by size/form'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000786 — Mayfair, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting separate re-judge.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Four-story red-brick Collegiate Gothic apartments, flat roof, slight T shape about 50x90 ft, crenellated parapet with cast-stone cap, concrete urns, shields, quoins, cast-stone window moldings and decorative metal awning/entry surround. Mapillary not used.

## Match decision

Chosen GERS `a2898dda-7c7e-4d42-ae24-e73f6857b405` v2, corrected-coordinate match, dist 29.9 m, area 379.7 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is displaced north; address-block footprint area 379.7 m2 converges with the nomination's roughly 50x90 ft T-plan, unlike the 203 m2 nearest to the bad point.
Anchor = footprint ring vertex-mean (-97.51503470, 35.48182556), never the NRHP point
([-97.51539069599994, 35.48367770600004]). Identity/evidence flags: identity_held: NRHP point displaced; address-block footprint selected by size/form.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.9 x 15.7 m frame at 178.6 degrees
   (footprint fill 0.86), roof/massing form `mayfair` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 4-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 13.5 m / total 14.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Stage-5 fix: geometry bug fixed (cyl() radius argument was 13.5 m, producing obscuring slabs; urns now r=0.32 m). Rebuilt to Section 7: slight-T plan from footprint, 4-bay east front floors 2-4, slit windows by entry, crenellated cast-stone-capped parapet with three urns, quoins, belt course, entry surround and metal awning; overshooting T-stem and 7-bay grid removed. Still HELD: identity_held (displaced NRHP point); awaiting separate re-judge.

## Judge reviews

# Judge — 12000786 Mayfair, The

Independent judge (separate from sculptor), cache-ok7-4. Evidence checked: nomination Section 7 text in cache and photos embedded in Text PDF (east front, south, rear, entry detail), sculptor README/sculpt.py, candidate render. Photos PDF is a placeholder; Text PDF photos were viewed by this judge.

Scores: 1/1/1/1/1 = 1.0
Verdict: HELD
Largest discrepancy: The candidate render is geometrically broken — repeated oversized cream wall/trim slabs obscure the building, with glTF bounds about 53.9x32.7 m versus the 26.9x15.7 m frame and documented roughly 50x90 ft slight-T plan; no readable four-bay east front, red-brick massing, crenellated parapet, urns, or entry awning survives.
footprintProblem: too-big

Critique: Massing/roof 1 — flat-roof/T intent in code is not realized in candidate geometry. Openings/bays 1 — documented 4-bay front (one window per bay, floors 2-4), slit windows by entry, and varied side patterns are not legible. Features 1 — crenellation/urns/quoins/awning code produces obscuring slabs, not Collegiate Gothic detail. Materials/color 1 — cream trim dominates; red brick/cast-stone contrast lost. Footprint fit 1 — model bounds roughly double the footprint frame; identity also held (NRHP point displaced, address-block footprint selected by size/form, area 379.7 m2).
Regression/detail check: Severe regression/complexity without evidence in render; window regularity, parapet urns/shields, chimney, and awning silhouette all fail. Fix transform/geometry first, then rebuild to Section 7: slight T, 4 bays, crenellated cast-stone-capped parapet with three urns, quoins, belt course, entry surround/awning.

## Re-judge (stage-5, separate judge)
Evidence/render checked: README stage-5 note, candidate.gltf (= rounds/stage-5.gltf, hash-verified) isometric render, prior JUDGE critique. Wall texture is ignored by the render pipeline, so materials scored from palette/code plus render.
Final scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Geometry bug is fixed (bounds ~28.9x16.6 m vs broken ~53.9x32.7 m) and the slight-T, 4-bay front, entry awning and parapet urns now read, but detail is small/sparse, roof slabs read pitched in iso, and identity_held from the displaced NRHP point remains.
footprintProblem: none
Critique: Massing 3 — slight-T plan, 4-storey flat-roof intent restored. Openings 3 — 4-bay east front floors 2-4 plus slit windows, 7-bay grid removed. Features 3 — crenellated cast-stone parapet, three urns, quoins, belt course, awning present but barely legible. Materials 3 — red-brick palette in code (render ignores wall texture). Footprint 2.5 — 379.7 m2 converges with ~50x90 ft plan, selected by size/form 29.9 m from displaced point.
Regression/detail check: No new unverified complexity beyond the stage-5 fix; window regularity/silhouette checked in render as noted above. HELD retained — below pass bar (mean>=3.5, none<3, footprint>=3) and/or evidence/identity flags unresolved; ship held with honest scores.
