---
nrhp_ref: '82000343'
name: Our Lady of Limerick Catholic Church
state: idaho
county: elmore
city: Glenns Ferry
address: 113 W. Arthur
gers_id: 0efeeff5-720f-4f69-b6f3-8e7f3b6b5d84
overture_version: 4
status: finished
held_reason: null
lon: -115.298815
lat: 42.9500224
eave_height_m: 4.7
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000343
sculpt: sculpt.py
anchor:
  lon: -115.298815
  lat: 42.9500224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005c9d52141ed35cc0ff30f8ea99794540bb74dda51ed35cc0a497079f9c794540f4dc425722d35cc04c6ce3f49a794540606523c621d35cc0a605d440987945405c9d52141ed35cc0ff30f8ea99794540
  bbox:
  - -115.298971
  - 42.9499589
  - -115.2987109
  - 42.9500922
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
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

# 82000343 — Our Lady of Limerick Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1915 Our Lady of Limerick: rectangular white-brick gable-roofed church 28x60 ft on concrete foundation, front-to-back ridge, partially outset steeple/belfry/entry tower centered on front, tall tent-roofed cross-surmounted steeple with crossed gables and pointed-arched louvered belfry openings, pointed-arch nave windows five bays deep with header-brick trim, round-arched main entrance with trisected fanlight, rectangular stained-glass pair at attic level. Photo viewed from east.

## Match decision

Top candidate score 34.0 at 6.0 m, 183 m2 19.2x9.5 m vs documented 18.3x8.5 m plus outset tower - chosen with margin over 311 m2 block south. No duplicate GERS in tranche.
Anchor = footprint ring vertex-mean (-115.2988150, 42.9500224), never the NRHP point
(-115.29871373099996, 42.950140807000025). Chosen candidate score 34.0, dist 6.0 m,
area 183.4 m2, evidence ['dist 6.0m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.2x9.5 m block on footprint axes (u at 17°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.7 m / total 13.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.86, 0.82, 0.74, 1], roof [0.32, 0.3, 0.3, 1], accent [0.62, 0.34, 0.26, 1], texture brick.
Gaps: Tower at east (+u) front per photo caption view from east; cross modelled, no statue. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 82000343

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Steeple is a squat wide pyramid rather than the tall narrow tent-roofed spire in the photo, though cross, crossed-gable belfry stage and outset tower are present.
footprintProblem: none

28x60 ft white-brick nave, front-to-back ridge, five pointed-arch bays per side, round-arched entry, attic window pair and steps match text and east photo; footprint dimensions converge.
