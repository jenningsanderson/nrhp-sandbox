---
nrhp_ref: 05000698
name: Cheyenne High School
state: wyoming
county: Laramie
city: Cheyenne
address: 2810 House Ave.
gers_id: 90995efa-528f-4c40-b7bd-1f1917b542d5
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: candidate 90995efa v2 point-in-footprint (score 90) named Laramie
  County School District 1, 4711.0 m2, height 8.91 m, 4 floors; uv bbox 66.6x73.9
  m vs documented 220x250 ft (67.1x76.2 m)
lon: -104.819913
lat: 41.1447824
eave_height_m: 12.4
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000698
sculpt: sculpt.py
anchor:
  lon: -104.819913
  lat: 41.1447824
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000a0000004884ebf67e345ac0714bf5ae8b924440f454e2957f345ac0e80bc62d8b924440d84a43e87b345ac03ca583f57f92444062ecce247b345ac02ff7c951809244408683ceb579345ac0144ceb257c9244404aecdade6e345ac0ec3d4b468492444090d7834971345ac07df9ae528b92444065bcf78175345ac00656c49f97924440fa111a1c80345ac0631b02918f9244404884ebf67e345ac0714bf5ae8b924440
  bbox:
  - -104.8203192
  - 41.1444137
  - -104.819267
  - 41.1452522
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000698 - Cheyenne High School

Bespoke `sculpt.py` (no arguments; writes `rounds/stage-1..2.gltf` and `candidate.gltf` == `rounds/stage-3.gltf`, sha256-verified). NPS Text+Photos fetched paced (no 429) to shared Wyoming cache 2026-12-31; Section 7 read, photos viewed. Rendered `render.png` with `pipeline/manual/render_fit.py` and visually compared. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE untouched (coordinator's). Status **PENDING-JUDGE**, publishable false.

## Evidence (Section 7 read; photos viewed)
Collegiate Gothic face-brick school 1921, 250x220 ft, three stories + partial basement, flat built-up roof, terra cotta string courses/coping/surrounds/portals; symmetrical east facade with stepped-parapet end extensions (double panels, three 3-light first-story windows), two Tudor-arch entrance extensions with paired windows above, four triple-window bays flanking and five paired in centre per Section 7 counts; north/south centred entrance extensions + six triple sets; west rear windows, 1937 corner additions in main slab, shallow 1950s west addition. Photos: SE, SW rear, NE front.
## Stages
1 Main slab, end/entrance/N-S extensions, stepped parapets. 2 Facade window counts, Tudor portals, side/rear windows. 3 Terra cotta double/single string courses, pilasters, portal surrounds, sign panel (lettering abstracted), end-panel outlines. Render east facade viewed vs NE-front photos: symmetry, portals, end extensions and string courses read; brick texture carries colour.
## Gaps
Terra cotta ornament/inscription abstracted; glass-brick south windows not distinguished. No Mapillary needed.

## Stage 5 fix (2026-12-31, judge HELD 3.3, footprintProblem none)
Addressed judge fix list: window units widened to paired/triple three-light proportions on east facade, entrance extensions, end extensions, north/south and west; pale terra-cotta sills and head bands added under/over every east-facade unit; double/single string courses and parapet coping strengthened (proud geometry); end-panel terra-cotta outlines completed with verticals and a mid rail; portal surrounds rebuilt as proud frames with label course; stepped-parapet profiles raised on end, entrance and north/south extensions (within 13.6 m total); south first-story glass-brick windows distinguished as pale panels with glazing bars (`render-south.png`). East render viewed against NE-front photos. `candidate.gltf` == `rounds/stage-5.gltf` (sha256-verified, clean rerun). Pending re-judge; JUDGE.md/index untouched.

## Judge reviews

# Judge review — 05000698 Cheyenne High School

Independent stage-3 judge (did not sculpt this model), 2026-12-31.
Evidence re-read/seen by judge: NPS nomination Text Section 7 and Photos
(SE/south, SW rear, NE/front), fetched paced (no 429, no Overpass),
plus `render.png` (east facade) and README/sculpt.py. Identity:
Cheyenne High School, 2810 House Ave., Cheyenne; GERS
`90995efa-528f-4c40-b7bd-1f1917b542d5` (named Laramie County School
District 1, point-in-footprint). Candidate identity verified:
`candidate.gltf` == `rounds/stage-3.gltf`, sha256
`41f8f6165aacfb3d63c8e0ec5c8df1b47f713e9e9bbf38c2154c0fcabadf6855`.

footprintProblem: `none` — uv bbox 66.6x73.9 m against documented
250x220 ft (76.2x67.1 m); the polygon is this building, additions
included, with no merged neighbour.

Scores: massing/roof 3.5, openings/bays 3.0, features 3.0,
materials/color 3.0, footprint fit 4.0 (mean 3.3)

What reads correctly: three-story Collegiate Gothic brick slab at
documented footprint and height; symmetrical east facade with two
Tudor-arch entrance extensions, stepped-parapet end extensions with
double panels and three first-story windows, four triple-window bays
flanking and five paired in the centre per Section 7 counts; north/
south centred entrances with triple sets; terra cotta string courses,
pilasters, portal surrounds, and sign panel present. Symmetry and
window regularity preserved, no regression at stage 3.

**Largest discrepancy:** the facade's identity features are too faint
at render scale — windows render as narrow dark slits instead of the
wide paired/triple three-light units with pale terra cotta sills and
surrounds in the photos, the double/single string courses and end-
panel outlines barely read, and the stepped parapets and Tudor
portals are small dark marks rather than terra cotta features. The
building is recognisable by massing and symmetry, not yet by its
Collegiate Gothic terra cotta system. Secondary: south glass-brick
first-story windows are not distinguished, and the flat roof slab
dominates because parapet coping is weak.

Fixes for next round (stage 4/5, in priority order):
1. Widen window units to paired/triple three-light proportions with
   pale terra cotta sills/surrounds so openings read at distance.
2. Strengthen string courses, coping, end-panel outlines, and portal
   surrounds (proud geometry and lighter terra cotta tone).
3. Raise stepped-parapet profiles on end/N-S extensions; distinguish
   the south glass-brick windows.

Verdict: **HELD-QUALITY (shipped, noted)** — pass bar mean ≥3.5, no
category <3, footprint fit ≥3; mean 3.3 misses the bar despite clean
footprint fit. Ship-everything: shipped with quality noted, not held
back.

## Independent stage-5 re-judge (2026-12-31, did not sculpt/fix)
Candidate verified `candidate.gltf` == `rounds/stage-5.gltf`, sha256 `c4fca8e23f63d79a24a8ed01198edbf3826301d8d5f89a53a1e57421d6a9d7ec`. Renders (east + south) vs cached NPS photos/text re-checked.
Scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.0, footprint fit 4.0 (mean 3.5). footprintProblem `none`.
Verdict: **PASS** (mean ≥3.5, no category <3, footprint fit ≥3; borderline).
Largest discrepancy: flat roof slab still dominates at render distance and terra-cotta system, though now legible (wider paired/triple windows, sills/head bands, string courses, end-panel outlines, portals, south glass-brick), remains faint vs photos.
Regression: none material — symmetry/window regularity preserved; widened units occasionally merge into dark bands.
