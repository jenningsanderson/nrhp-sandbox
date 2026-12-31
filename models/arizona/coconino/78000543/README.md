---
nrhp_ref: '78000543'
name: Weatherford Hotel
state: arizona
county: coconino
city: Flagstaff
address: 23 N. Leroux St.
gers_id: b837448d-af47-4685-b95b-1217dadd5199
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64901993
lat: 35.19844391
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000543
sculpt: sculpt.py
anchor:
  lon: -111.64901993
  lat: 35.19844391
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000b329b2318ae95bc07122556f689941404120e1c58ce95bc053d55f0a6a9941403a5d71cc8de95bc0902dcbd7659941404d5b6d0f8ce95bc0eaee95d4649941409c7aee4e88e95bc0bc5cc47762994140556f682588e95bc07a6d3656629941407fac962a87e95bc090e513686699414038cf222587e95bc0661eaff666994140dfe2e13d87e95bc0013f9935679941400eac996b87e95bc0a769616067994140723a24108ae95bc05f9dbef968994140b329b2318ae95bc07122556f68994140
  bbox:
  - -111.6492797
  - 35.1983135
  - -111.6488736
  - 35.1985486
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000543 — Weatherford Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Weatherford Hotel: brick faced in coursed rough red sandstone with light foundation stone, three floors (19ft ground/12ft second ceilings originally), pilaster-divided windows, third-floor east-corner oriel with three 1/1 windows topped by round windows and fish-scale shingles, stone labels/arches; balcony and cone cupola removed 1929 and therefore NOT modelled. Text+historic photo viewed.

## Match decision

Chosen GERS `b837448d-af47-4685-b95b-1217dadd5199` v1, score 52.1, dist 12.9 m,
area 541.7 m², name 'Weatherford Hotel', sources ['OpenStreetMap'],
evidence ['dist 12.9m', "name-sim 1.00 'Weatherford Hotel'"]. awaiting judge; named footprint chosen over nearer merged 1147m2 candidate.
Anchor = footprint ring vertex-mean (-111.64901993, 35.19844391), never the NRHP point [-111.64882764999999, 35.19823643600006].
Modelled rect 29.4×16.3 m on footprint PCA axes (u at -12.9°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 8, sides 6, floors [(0.5, 3.6), (4.6, 7.2), (8.2, 10.4)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.62, 0.34, 0.26, 1] / roof [0.35, 0.32, 0.3, 1] / accent [0.85, 0.8, 0.7, 1], texture stone — from documented materials, not generic tan.
Heights eave 11.0 m / total 12.2 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

east-corner oriel enlarged/protruding with corbel, fish-scale cap, 3 round windows + lights; pilasters dividing bays; light foundation; removed balcony/cupola still NOT modelled. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 78000543 Weatherford Hotel (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: defining third-floor east-corner oriel with round windows/fish-scale shingles absent or illegible
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Named footprint chosen over nearer merged candidate is sound. Three-story red-sandstone palette and regular pilaster-divided bay rhythm are plausible, and removed balcony/cone cupola are correctly NOT modelled despite historic photo. But oriel, stone labels/arches and light foundation do not read; block is generic.

## Regression / detail check
Windows regular X panes; cornice band triangular-patterned; no unevidenced cupola/balcony/chimney/dormer — good restraint; oriel omission is the silhouette gap.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: third-floor east-corner oriel with round windows/fish-scale shingles still barely legible at far corner in either view
footprintProblem: none

### Critique
Stage-5 enlarged/protruded oriel with corbel, fish-scale cap, round windows, pilasters and light foundation; removed balcony/cupola correctly still not modelled. Three-floor mass, regular pilaster-divided bays and red sandstone/light foundation palette are strong, named footprint chosen over merged candidate. Oriel remains tiny/hidden, so features cap at 3 and mean below pass.

### Regression / detail check
No regression vs stage-3; no reintroduced balcony/cupola (silhouette detail correct). Window regularity good; oriel detail present but illegible, no invented signage.
