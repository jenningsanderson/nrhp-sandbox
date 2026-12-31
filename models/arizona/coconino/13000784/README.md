---
nrhp_ref: '13000784'
name: Albright, Horace M., Training Center
state: arizona
county: coconino
city: Grand Canyon
address: Albright Ave. & Center Rd.
gers_id: e1790463-1271-4bc6-8ccf-8e659d0c37d5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.13390186
lat: 36.05091103
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000784
sculpt: sculpt.py
anchor:
  lon: -112.13390186
  lat: 36.05091103
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000eded3b2b8e085cc02ae7e6768a064240dfd7ed5891085cc047c60f3a8d0642407ab0202892085cc04ebdc9ca8a06424003249a4091085cc0c52176018a0642407f0bfcf293085cc0d5ed47e581064240f6f9de9593085cc00516c094810642407eac3b7194085cc0781f91007f0642409bbc129296085cc05f33afd9800642402ab9799997085cc08abeccc17d064240afc0464893085cc0d9dd4d017a064240d3ca733392085cc02bfe4a427d064240b084ffbe90085cc0c11f7efe7b064240faa12d428c085cc07ea3c27d890642408884effd8d085cc0eee2a2ff8a064240eded3b2b8e085cc02ae7e6768a064240
  bbox:
  - -112.1342529
  - 36.0505983
  - -112.1335607
  - 36.0511849
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000784 — Albright, Horace M., Training Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Complex principal modelled: Kowski Hall one-story lineal pinkish concrete-block Modernist hall, irregular gabled membrane/standing-seam roof, ganged windows with mullions, concrete-block chimney, low hyphen to office wing; two-story gabled dormitories with continuous porches noted but footprint is merged complex. Text read; Photos not digitized.

## Match decision

Chosen GERS `e1790463-1271-4bc6-8ccf-8e659d0c37d5` v2, score 34.7, dist 129.7 m,
area 1621.9 m², name 'Horace M. Albright Training Center', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['polygon-overlap 0.05 of footprint', "name-sim 0.73 'Horace M. Albright Training Center'", 'house-number in building name']. complex/merged: 6 contributing buildings, named footprint 1622m2; modelled hall mass only, identity_held.
Anchor = footprint ring vertex-mean (-112.13390186, 36.05091103), never the NRHP point [-112.13568923548527, 36.05080517970726].
Modelled rect 52.7×27.8 m on footprint PCA axes (u at 55.3°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 9, sides 3, floors [(1.0, 3.4)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.78, 0.62, 0.55, 1] / roof [0.5, 0.52, 0.5, 1] / accent [0.3, 0.35, 0.38, 1], texture brick — from documented materials, not generic tan.
Heights eave 4.2 m / total 6.4 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

shrunk 52.7m merged hall to 32x12.5m Kowski Hall centred in footprint + hyphen/office wing; ganged mullioned dark window bands; irregular two-pitch gable; floating roof rail/pergola removed, attached entry canopy. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 13000784 Horace M. Albright Training Center (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 2/2/2/3/1 = 2.00
Verdict: HELD
Largest discrepancy: merged 1622m2 named footprint for a 6-building complex modelled as one 52.7m hall mass; identity_held
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Pinkish concrete-block palette matches Kowski Hall, but ganged mullioned windows render as small sparse slots, the irregular gabled membrane/standing-seam roof is a plain gable, and dormitories/hyphen/office wing are conflated into the merged mass. Photos not digitized.

## Regression / detail check
Detached rail/pergola-like element floats above roof with no evidence; windows too regular/small vs ganged bands; chimney evidenced but tiny; no signage invented.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged 1622m2 named footprint for 6-building complex; Kowski Hall modelled centred within it, identity_held
footprintProblem: merged

### Critique
Stage-5 shrank 52.7m merged hall to 32x12.5m hall plus hyphen/office wing, added ganged mullioned dark window bands and irregular two-pitch gable, removed floating roof rail. Hall mass now plausible and pinkish concrete-block palette matches, but window band renders as one overwide black slot, wing reads semi-detached, dormitories/porches conflated/absent. Photos not digitized.

### Regression / detail check
Floating pergola/rail regression removed vs stage-3; no new detached elements. Ganged band regularity evidenced but over-simplified; chimney tiny; no invented signage.
