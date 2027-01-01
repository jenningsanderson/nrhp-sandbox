---
nrhp_ref: '89000185'
name: Nicholas County High School
state: west-virginia
county: nicholas
city: Summerville
address: Main St.
gers_id: bef1986e-87c1-4c61-806e-6ea6275f5c51
overture_version: 2
status: finished
held_reason: null
lon: -80.857671425
lat: 38.2808673375
eave_height_m: 10.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000185
anchor:
  lon: -80.857671425
  lat: 38.2808673375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cd34ab88e43654c0b23f9afbf5234340604436ebe73654c0dd54ee4ff32343401fa0fb72e63654c0c11fd9b7ee2343408cd58b46e33654c0859f9339f1234340ebc9575de23654c04b4b9b60ee234340c9fc48b6df3654c038c0cc77f0234340df77c201e33654c0f11c80c3fa2343400200b672e53654c0aad216d7f8234340cd34ab88e43654c0b23f9afbf5234340
  bbox:
  - -80.8579052
  - 38.2807122
  - -80.8574043
  - 38.2810902
publishable: true
footprint_problem: assumptive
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

# 89000185 — Nicholas County High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Renaissance Revival school 1913 'Old Main', two-story coursed rusticated sandstone with raised basement, T plan c.125x43 ft, flanking front projections with triangular pediments, recessed entrance with arched pediment and crenelated one-story bay, paired multi-pane doors/transoms, paired 2/2 windows, smooth belt courses, side pedimented parapets and projecting entrance bays, rear auditorium with stone buttresses, narrow windows and attic windows. Photo: rusticated stone front, pedimented end projection, paired tall windows, belt courses.


## Match decision

Dist 15.0 m, name-sim 0.59 'Nicholas County Board of Education' (reuse), score 39.8, 930.2 m2 T footprint; accepted on name+form convergence.
Anchor = footprint ring vertex-mean (-80.857671425, 38.2808673375),
never the NRHP point [-80.85736130599997, 38.28095994300003]. Footprint 930.2 m2,
dist 15.0 m, score 39.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Nicholas County Board of Education. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.4 m, total 11.6 m from nomination
description + photo proportion; Overture height 8.237046241760254 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix (held, pending re-judge)
Implemented JUDGE.md fixes, largest first: front pediments rebuilt as
full-height masonry front projections with pediment gables (no floating
corner slabs); entrance bay given crenellated parapet (merlons),
arched-pediment gable, arched transom and stepped stone surround;
roof planes lightened and set back behind parapets; side entrance bays
opened with doors and pedimented parapets; buttresses added along
auditorium sides as well as rear; foundation slab split to the T plan.
`rounds/stage-5.gltf` == `candidate.gltf`; `render.png` regenerated.
Held pending re-judge; not re-judged by fixer.

## Stage 6 fix (held, pending re-judge)
Roofs lightened to pale stone-grey, lowered and set well back behind
taller masonry parapets with deep trim cornices so they no longer
dominate; front pediment projections deepened/widened with larger
pediments, pilasters, cornice and tympanum windows; entrance bay
enlarged with bigger crenellation, taller arched pediment, arched
transom/window and deeper stepped surround. `rounds/stage-6.gltf` ==
`candidate.gltf`; `render.png` regenerated. Held pending re-judge;
not re-judged by fixer.

## Stage 7 fix (held, pending re-judge)
Per photo (roof invisible behind deep cornice/parapet): both hip roofs
removed entirely; flat roof decks shrunk and inset ~3 m behind taller
masonry parapets with thick trim rim caps and stone inner terraces, so
no roof plane sits in front of or above the parapet. Front pediment
projections widened to 7.5 m and deepened to 2.4 m proud, pediments
3.0 m rise as masonry prisms with stepped stone coping, wide pilasters
and 1.5 m tympanum arch windows; pedimented parapets added on both end
elevations. Entrance bay enlarged to 8.4 m wide / 3.0 m proud with
0.85x0.95 m merlons on front and sides, deeper stepped surround, and a
7.4 m arched pediment on the facade above it rising to 9.9 m. Paired-
window bay rhythm kept. `rounds/stage-7.gltf` == `candidate.gltf`
(md5 39a833b7520a27a16962b06dc817b90d); render viewed. Held pending
re-judge; not judged by fixer.

## Judge reviews

# JUDGE — 89000185 Nicholas County High School

Independent judge (did not sculpt). Evidence: Section 7/photo (1913 Renaissance Revival Old Main, two-story rusticated sandstone on raised basement, T plan c.125x43 ft, flanking front projections with triangular pediments, recessed arched-pediment entrance with crenelated one-story bay, paired 2/2 windows, belt courses, side pedimented parapets/entrance bays, rear auditorium with buttresses, narrow and attic windows); render and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | T-plan front block plus rear auditorium present, but both carry heavy dark hip roofs and the front pediments are thin floating gable slabs at the corners. |
| Openings/bays | 3.5 | Paired tall front windows, belt-course levels and narrow arched auditorium windows with attic row present; side entrance bays not opened. |
| Features | 3.0 | Entrance bay, belt courses and rear buttress boxes present; arched pediment, crenellation, stepped surrounds and side pedimented parapets missing. |
| Materials/color | 3.5 | Rusticated sandstone palette correct; roofs too dark/dominant against stone parapet read in photo. |
| Footprint fit | 3.5 | 930.2 m2 T footprint, name-similarity 0.59 to Board of Education reuse at 15.0 m, score 39.8; accepted on name+form, not point-in-footprint. |

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Front pediments/entrance: floating corner gable slabs and a plain entrance box miss the pedimented projections and crenelated arched entrance.

Specific fix instructions:
- Build pediments as masonry front-projection gables, add arched pediment + crenellation/stepped surround to entrance bay.
- Lighten/set back roof planes behind parapets; add side entrance bays and buttresses along auditorium sides, not only rear.
- Regression/detail: paired-window rhythm regular; silhouette defect is pediment/roof, no statue/spire-type error.

footprintProblem: assumptive

## Re-judge — stage 5 (independent, did not sculpt/fix)
Side entrance bays, auditorium side buttresses and parapet setbacks are added and paired-window rhythm shows no regression. In the render, however, both dark hip roofs still dominate, front pediment projections and the crenellated arched entrance read as small token caps rather than masonry identity features, so Features does not rise enough to pass.
Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Oversized dark hip roofs still overwhelm the pedimented stone front in the photos.
footprintProblem: assumptive

## Re-judge — stage 6 (independent, did not sculpt/fix)
Roofs are paler and paired-window rhythm, side entrance bays and auditorium buttresses show no regression, but in the render the two large hip roofs still dominate the whole composition and sit in front of, not behind, any legible parapet. The front pediment projections and crenellated arched entrance still read as small token triangles/caps on the stone front rather than the full-height masonry projections and entrance identity in the photo, so Features does not rise.
Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Oversized hip roofs still overwhelm the pedimented rusticated-stone front, with pediments/entrance remaining token-sized.
footprintProblem: assumptive

## Re-judge — stage 7 (independent, did not sculpt/fix)
Removing both hip roofs for flat decks inset behind taller parapets finally matches the photo, where no roof shows above the deep cornice, and the enlarged 7.5 m pedimented front projections, 8.4 m crenellated entrance bay with arched pediment and stepped surround, side pedimented parapets/entrance bays, belt courses and auditorium buttresses are now identity-scale rather than token caps. Paired-window rhythm, narrow/attic auditorium windows and rusticated sandstone palette show no regression, and there is no silhouette-detail error of the spire/statue type; the grey triangular patches on the inset decks and busy parapet rim read heavy from above but do not outweigh the corrected front. Footprint remains accepted on name+form convergence (15.0 m, name-similarity 0.59), not point-in-footprint.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: From above, the inset flat decks with grey triangular patches and battlement-like parapet rim still read heavier than the plain deep cornice/parapet in the photo.
footprintProblem: assumptive
