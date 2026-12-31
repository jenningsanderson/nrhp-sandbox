---
nrhp_ref: 100004878
name: Toquerville Hall
state: utah
county: washington
city: Toquerville
address: 212 North Toquerville Blvd.
gers_id: e1468b57-4e72-4b07-bd0d-f1591b789ec3
overture_version: 2
status: finished
identity_held: false
lon: -113.2846576
lat: 37.254941083333335
eave_height_m: 5.2
total_height_m: 10.4
materials:
  nomination_text: https://history.utah.gov/wp-content/uploads/2019/09/PRES-UT_Washington-County_Toquerville-Hall.pdf
  nomination_photos: https://history.utah.gov/wp-content/uploads/2019/09/PRES-UT_Washington-County_Toquerville-Hall.pdf
    (photos in same form; NPS pdfhost not digitized)
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004878
anchor:
  lon: -113.2846576
  lat: 37.254941083333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ba4c4d8237525cc06ccec133a1a042407d563e703a525cc0fba24e8aa0a04240d00f7e3d3a525cc0a3bfe14f9ea04240623bce2335525cc020ad7b759fa04240918ebcbd35525cc0f2cd3637a6a042403d597be937525cc0524c39baa5a04240ba4c4d8237525cc06ccec133a1a04240
  bbox:
  - -113.2848168
  - 37.2548313
  - -113.2844934
  - 37.2550725
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 100004878 — Toquerville Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

One-story Greek Revival temple-form meetinghouse facing west: taller/wider 1879 west addition with cornice returns and paired Italianate brackets, smaller 1867 section behind (east), belfry on west gable (bell from Silver Reef), stuccoed adobe on stone foundation with stone water table, tall side windows; 2005 L-shaped Neo-Traditional city-office ell at rear (east), gable ridge N-S, reads as distinct building. Nomination photo/elevations/floor plan viewed.

## Match decision

Candidate e1468b57 point-in-footprint, score 90.0, 394 m2 incl. 2005 ell; accepted.
Anchor = footprint ring vertex-mean (-113.2846576, 37.254941083333335), never the NRHP point
[-113.28463999999997, 37.254882000000066]. Footprint 394.5 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 10.4 m. 1879 eave 5.2/ridge 8.2, belfry to 10.4 m from elevation drawings vs ~12 m hall width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4/4/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Italianate bracket/cornice-return detail and the distinction between 1879 hall, 1867 section and 2005 ell are simplified; belfry and tall side windows read correctly.
footprintProblem: none
Regression check: Tall windows in regular rhythm, gable roofs correct (not flat), no floating features; window X marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Point-in-footprint 394 m2 incl. 2005 ell; stucco tan wall and dark roof match photo. All categories meet the bar.
