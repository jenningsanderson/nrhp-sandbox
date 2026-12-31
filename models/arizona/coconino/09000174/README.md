---
nrhp_ref: 09000174
name: Ice House, The
state: arizona
county: coconino
city: Flagstaff
address: 201 E. Birch Ave.
gers_id: 4fdfd452-cc49-406e-8807-86f599fade81
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64636332
lat: 35.20013234
eave_height_m: 7.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000174
sculpt: sculpt.py
anchor:
  lon: -111.64636332
  lat: 35.20013234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008797f10060e95bc018265305a3994140455a74fc61e95bc093043cc49a99414025123b095be95bc0e33d624f96994140674fb80d59e95bc0675f79909e9941408797f10060e95bc018265305a3994140
  bbox:
  - -111.6466056
  - 35.1998996
  - -111.6460604
  - 35.2002875
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000174 — Ice House, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Limestone-chunk-in-concrete industrial ice plant; predominantly flat roof on steel girders/asphalt, two-story section with sloping roof, east front thin metal beams on concrete blocks under wooden roof overhang, original ICE sign mounted, sparse industrial openings, loading entry/ramp east. Text read; Photos PDF not digitized.

## Match decision

Chosen GERS `4fdfd452-cc49-406e-8807-86f599fade81` v2, score 90.0, dist 0.0 m,
area 1239.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['point-in-footprint', 'dist 0.0m']. footprint 1240m2 vs nomination 150x240ft historic plant: modelled footprint is surviving portion, identity point-in-footprint.
Anchor = footprint ring vertex-mean (-111.64636332, 35.20013234), never the NRHP point [-111.64633769299996, 35.20008020700004].
Modelled rect 37.7×31.0 m on footprint PCA axes (u at -34.5°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 4, sides 5, floors [(1.2, 3.2), (4.2, 6.0)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.72, 0.68, 0.58, 1] / roof [0.3, 0.3, 0.32, 1] / accent [0.15, 0.35, 0.55, 1], texture stone — from documented materials, not generic tan.
Heights eave 7.5 m / total 9.0 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

ICE sign rebuilt as legible block letters on tall front wall (was floating over low roof); sparse small high dark industrial openings replacing domestic blue windows; loading door kept; overhang beam+posts attached to wall. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 09000174 The Ice House (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: defining original ICE sign absent; footprint is only the surviving portion of the 150x240ft historic plant
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Flat-roofed industrial block and sloping two-story section read correctly in mass, and limestone-chunk palette is documented, but sparse blue regular windows contradict sparse industrial openings/loading entry and the east beam-and-overhang front is barely legible. Photos not digitized, so openings are inference. Point-in-footprint identity is strong.

## Regression / detail check
Bright blue panes unevidenced; window regularity too domestic for an ice plant; no unevidenced chimney/dormer; sign omission is silhouette-critical.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: defining original ICE sign still not legible in either render view; footprint is only surviving portion of 150x240ft historic plant
footprintProblem: too-small

### Critique
Stage-5 replaced domestic blue windows with sparse small high dark industrial openings, kept loading door and attached overhang beam/posts (visible opposite view). Flat/sloping industrial mass and limestone-chunk palette are right and point-in-footprint identity strong, but claimed block-letter ICE sign does not read on tall front wall in candidate or opposite view, so features stay 2. Photos not digitized; openings remain inference.

### Regression / detail check
Blue-pane regression removed; opening regularity now industrial-sparse, not domestic. No invented chimney/dormer; sign omission remains silhouette-critical.
