---
nrhp_ref: '11000044'
name: Vail Post Office, Old
state: arizona
county: pima
city: Vail
address: 13105 E Colossal Cave Rd
gers_id: 3a0f5561-e1cd-4360-b0a3-05657478860a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.71253396
lat: 32.04772676
eave_height_m: 3.1
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000044
sculpt: sculpt.py
anchor:
  lon: -110.71253396
  lat: 32.04772676
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b81105e998ad5bc0fe9dedd11b06404004029d499bad5bc0d32c75351e06404092a2df089cad5bc02d7eae111c0640409494aaa399ad5bc0347568a219064040b81105e998ad5bc0fe9dedd11b064040
  bbox:
  - -110.7126486
  - 32.0476573
  - -110.7124579
  - 32.0477969
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 11000044 — Vail Post Office, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1908 single-story adobe (west) + stone-rubble (east) post office, 50x21 ft, corrugated tin roof, 1070 sq ft. Section 7 read; photos in text PDF.

## Match decision

Chosen GERS `3a0f5561-e1cd-4360-b0a3-05657478860a` v1, score 39.7, dist 0.3 m,
area 134.8 m², sources OpenStreetMap, evidence ['dist 0.3m'].
score39.7 dist0.3m area135m2; documented 15.2x6.4m fits footprint diagonal.
Anchor = footprint ring vertex-mean (-110.71253396, 32.04772676), never the NRHP point
(-110.71253963999999, 32.04776796900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×6.4 m modelled mass on footprint axes
   (u at -23.9°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.1 m / total 4.3 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: east section now grey stone (roof mat) with staggered protruding rubble blocks on 3 faces vs lime-plastered adobe west; centre doorway with paired symmetric windows. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.86, 0.74, 0.56, 1] roof [0.52, 0.52, 0.5, 1] accent(dark glass) [0.12, 0.15, 0.18, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 11000044 Vail Post Office, Old

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: opening pattern is generic/inferred and east stone-rubble section reads only as pale trim, not rubble masonry distinct from west adobe
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Documented 50x21 ft single-story mass and side-gabled corrugated-tin roof are modelled at exact 15.2x6.4 m; adobe-west/stone-east split and foundation band present. Earth-tinted walls plausible over white lime plaster, grey tin correct. Windows/door are regular but not verified against Section 7 alterations (e.g. south center doorway); no stabilization supports/signage, appropriately not invented. Footprint 135 m2 vs 1070 sq ft documented, fit adequate but not exact.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: east stone-rubble now distinct but protruding rubble blocks are caricatured/over-regular; west wall earth-tan rather than lime plaster, openings unverified (photos placeholder)
footprintProblem: none

### Critique
Documented 50x21 ft (15.2x6.4 m) single-story mass, side-gabled corrugated-tin roof, centre doorway with paired windows and adobe-west/stone-east split all present per Section 7. Grey stone east section now reads distinct from west, but staggered protruding blocks exaggerate rubble masonry beyond evidence. Palette wall [0.86,0.74,0.56], roof/stone grey [0.52,0.52,0.5]; tin and stone sharing one grey conflates materials. Footprint 135 m2 vs 1070 sq ft documented, adequate.

### Regression / detail check
Vs stage-3: material distinction fixed, but rubble-block complexity is the one added-without-evidence element - flagged, not a window regression. Openings regular/symmetric, no overlapping irregular windows. No unevidenced dormers/signage/chimney; stabilization supports appropriately absent.
