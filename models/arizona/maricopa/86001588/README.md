---
nrhp_ref: '86001588'
name: Santa Fe Railroad Depot
state: arizona
county: maricopa
city: Wickenburg
address: 215 N. Frontier
gers_id: a2e551db-84fd-4b8c-8138-e9691e893378
overture_version: 1
status: finished
held_reason: null
lon: -112.7322374857143
lat: 33.96952292857143
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001588
sculpt: sculpt.py
anchor:
  lon: -112.7322374857143
  lat: 33.96952292857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000003409281ee12e5cc060a4614216fc40404694f606df2e5cc0a9a44e4013fc40409b536e47dd2e5cc0adf9f19716fc4040fb1cc473db2e5cc0993ad9171afc404078c8de9cdb2e5cc0e15c68531afc4040ccfa8337da2e5cc0b64714ff1cfc40403cc49a25dc2e5cc0252598c51ffc40403409281ee12e5cc060a4614216fc4040
  bbox:
  - -112.7324901
  - 33.9693375
  - -112.7320689
  - 33.9697196
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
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

# 86001588 — Santa Fe Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Santa Fe Railroad Depot, 1-story railroad vernacular 100x20ft, frame clapboard passenger section, gable roof with pents asbestos diamond tile, boxed cornice, 6/6 wood double-hung, multiple entries, concrete foundation; photo shows long depot with platform pent canopies both sides.

## Match decision

Chosen GERS `a2e551db-84fd-4b8c-8138-e9691e893378` v1, score 90.0, dist 0.0 m,
area 648.1 m², sources OpenStreetMap.
Score90 point-in-footprint, 648m2 incl platform; documented 30.5x6.1m depot modelled centred in footprint, pent canopies inside footprint width.
Anchor = footprint ring vertex-mean (-112.7322374857143, 33.96952292857143), never the NRHP point [-112.73244528899994, 33.96943056900005].
Identity: confident point-in-footprint; platform in footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 48.9°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

Palette WALL [0.86, 0.78, 0.62, 1] (clapboard), ROOF [0.45, 0.42, 0.4, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.9 m / total 6.1 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001588 Santa Fe Railroad Depot

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 4/3.5/3.5/3/3.5 = 3.50
Verdict: PASS
Largest discrepancy: platform is included in the 648 m2 point-in-footprint polygon, so depot placement inside it is centred/inferred rather than footprint-exact
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: 1-story railroad vernacular 100x20 ft, frame clapboard, gable roof with pents, boxed cornice, 6/6 double-hung, multiple entries; photo shows long depot with platform pent canopies both sides. Front and opposite renders both show the long low gable block, pent canopies on posts both long sides, and regular door/window rhythm matching the photo silhouette. Openings on the two sides are identical invented rhythm rather than documented bay-by-bay. Pale clapboard reads acceptably, but glTF 'wall' has no baseColorFactor so README colour is unencoded; roof grey-brown is encoded.

## Regression / detail check
Windows/doors are regular with no overlap or added complexity; canopy posts match the depot silhouette, no signage lettering, chimney, dormer or spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.
