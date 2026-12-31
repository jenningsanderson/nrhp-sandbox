---
nrhp_ref: 88002308
name: Bowles House
state: colorado
county: adams
city: Westminster
address: 3924 W. 72nd Ave.
gers_id: e3b37394-6271-41b8-a34a-a7198ae9964b
overture_version: 2
status: finished
held_reason: null
lon: -105.0387996
lat: 39.826912575
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002308
sculpt: sculpt.py
anchor:
  lon: -105.0387996
  lat: 39.826912575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008cca3ca87a425ac0ba1c65b3d9e94340fcaa5ca87c425ac07f8eeacfd9e94340fcc165ba7c425ac02dca11d7d6e943408ce145ba7a425ac0fd1763bbd6e943408cca3ca87a425ac0ba1c65b3d9e94340
  bbox:
  - -105.0388628
  - 39.8268656
  - -105.0387364
  - 39.8269596
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 88002308 — Bowles House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (north front/porch))

Two-story Italianate red sand-brick residence, symmetrical north facade with centre entrance, steep single front gable with arched centre window, hipped asphalt-shingle roof, widow's walk with iron cresting and two brick chimneys on each side. One-over-one sash with segmental/semicircular arched headers and radiating voussoirs. Reconstructed two-story front porch on turned posts with brackets; enclosed east side porch shed roof.

## Match decision

Named Bowles House candidate score 46.6 at 18.4 m, margin 41.7; square 10.5×10.0 m plan fits.
Chosen GERS `e3b37394-6271-41b8-a34a-a7198ae9964b` v2, score 46.6, dist 18.4 m,
area 105 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.945051193237305.
Anchor = footprint ring vertex-mean (-105.0387996, 39.826912575), never the NRHP point [-105.03863247399994, 39.82710151300006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×10.0 m block (u at -2.1°, front N), square 2-story block, hip roof + front gable.
2. Openings/features: symmetrical arched sash, centre door.
3. Refinement: two-story porch, chimneys, widow's walk rail.

Heights eave 6.4 m / total 9.6 m — Eave 6.4m/total 9.6m from two-story form + photo; Overture 4.95m low.
Gaps/inference: East enclosed porch simplified. Mapillary not used.

## Judge reviews

# Independent judge — adams/88002308

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Widow's walk cresting/voussoirs and east enclosed porch coarse; brick pale vs red sand-brick.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
