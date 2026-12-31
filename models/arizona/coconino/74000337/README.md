---
nrhp_ref: '74000337'
name: Grand Canyon Railroad Station
state: arizona
county: coconino
city: Grand Canyon
address: Grand Canyon National Park Rte. 8A
gers_id: 7e07b28e-09f2-4884-b14b-f00ec8afeb44
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.13668363
lat: 36.05678641
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000337
sculpt: sculpt.py
anchor:
  lon: -112.13668363
  lat: 36.05678641
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000087e17e1bbd085cc04ce94fd147074240e461461dc2085cc04718ab7246074240e4ee18c3c1085cc0c645ff1543074240fcd4c276c1085cc04ffbf72a43074240bcbd5aa4bf085cc0aebb79aa4307424080eac48abf085cc07ff55db64207424017fb26a8bc085cc09c5088804307424087e17e1bbd085cc04ce94fd147074240
  bbox:
  - -112.1368478
  - 36.0567234
  - -112.1365147
  - 36.0568792
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 74000337 — Grand Canyon Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Grand Canyon Depot: log/wood-frame, central 2.5-story section gable N-S intersecting 1.5-story east/west wings gables E-W (cross-gable kept legible), green asbestos shingles, dark-brown logs/shingles, south gable Santa Fe logo + GRAND CANYON letters, projecting log bay under small gable, paired casements with 6-light transoms, passenger platform canopy on paired log posts. Text+photo viewed.

## Match decision

Chosen GERS `7e07b28e-09f2-4884-b14b-f00ec8afeb44` v2, score 29.6, dist 74.9 m,
area 373.2 m², name 'Grand Canyon', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ["name-sim 0.59 'Grand Canyon'", 'house-number in building name']. identity by station name/size despite 74.9m point offset; identity_held.
Anchor = footprint ring vertex-mean (-112.13668363, 36.05678641), never the NRHP point [-112.13706991299995, 36.056086769000046].
Modelled rect 22.8×14.7 m on footprint PCA axes (u at 18.5°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 9, sides 4, floors [(0.9, 2.7), (3.8, 5.2)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.3, 0.2, 0.13, 1] / roof [0.25, 0.38, 0.3, 1] / accent [0.75, 0.7, 0.55, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 5.2 m / total 8.6 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

platform canopy split into three sections attached to wings/centre with aligned outer edge; GRAND CANYON block-letter sign band on gable front + Santa Fe disc retained; starburst panes -> narrow dark glass. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 74000337 Grand Canyon Railroad Station (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: GRAND CANYON lettering/Santa Fe logo absent and platform canopy is detached flat planes on thin posts
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Best of tranche: central 2.5-story cross-gable with 1.5-story east/west wings is legible, green asbestos-shingle roof over dark log/wood palette matches nomination, paired casements suggested. Identity by station name/size despite 74.9m point offset (identity_held) caps footprint at 3. Projecting log bay/sign gable not clearly read.

## Regression / detail check
Starburst window panes over-regular; canopy planes detached from building; no unevidenced chimney/dormer; signage omission noted, not invented.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: GRAND CANYON lettering still illegible black blobs on gable and platform canopy renders as fragmented green planes; identity_held despite 74.9m point offset
footprintProblem: none

### Critique
Best of tranche: central 2.5-storey cross-gable with 1.5-storey wings legible both views, green asbestos-shingle roof over dark log palette matches, paired casements suggested. Stage-5 attached canopy in three sections and added sign band/Santa Fe disc, but lettering does not read and canopy planes are broken/overlapping. Projecting log bay weak. Footprint capped at 3 by identity.

### Regression / detail check
Detached canopy regression largely fixed vs stage-3, though canopy fragmentation is a detail defect. Window regularity good, starburst panes removed; signage attempted as documented, not invented.
