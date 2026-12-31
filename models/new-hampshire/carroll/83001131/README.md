---
nrhp_ref: 83001131
name: Hansen's Annex
state: new-hampshire
county: carroll
city: Center Sandwich
address: Main St.
gers_id: d5a6a818-e8ed-445b-bbb0-7716c621b494
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (carroll-2): assumptive merged annex+main-house+wing+garage
  footprint dominates plan extent, footprint fit below bar (JUDGE)'
lon: -71.43848866249999
lat: 43.807017762499996
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001131
sculpt: sculpt.py
anchor:
  lon: -71.43848866249999
  lat: 43.807017762499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f66c0cf013dc51c0ce1d58e949e74540f7ff160912dc51c005f5d2b947e74540fee263c10edc51c03d3d5bac4de745405215095c0ddc51c05c8a50114ce745407dc800f50bdc51c08445459c4ee745400ad6389b0edc51c00cc1bba651e745405c525a2412dc51c04534153d4be7454044dfddca12dc51c0d3d457fc4be74540f66c0cf013dc51c0ce1d58e949e74540
  bbox:
  - -71.4387169
  - 43.8068764
  - -71.4382298
  - 43.8071793
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (carroll-2): assumptive merged annex+main-house+wing+garage
    footprint dominates plan extent, footprint fit below bar (JUDGE)'
  sculptor_agent: ae25bf2c-0de0-415d-93f9-b3c1233f7b59
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001131 — Hansen's Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF page 1 viewed)

Two-story framed dwelling, fieldstone foundation, clapboard, gable roof, central chimney, facade NE to Main St three bays, central doorway with sidelights between antae under flat entablature, flanking 6/6 windows with blinds, three smaller second-floor windows, one room deep, each end one window per floor, gable louvers, NW doorway to main house and one-story gable wing (2 windows NW, 3 SE), modern vestibule and one-car garage NW. Photo 1 viewed: white 3-bay facade, dark shutters, central chimney, garage right.

## Match decision

assumptive identity_held: REJECTED top fc9ce9ce named Federated Church (church class) ; chosen unnamed d5a6a818 420m2 at 22.8m (<=25m) is merged annex+main house+wing+garage complex, annex modelled at SE/front portion, rest subordinate. Chosen GERS `d5a6a818-e8ed-445b-bbb0-7716c621b494` v2, score 17.2,
dist 22.8 m, area 420 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.43848866249999, 43.807017762499996), never the NRHP point [-71.43870326099994, 43.80722587300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -38.3°),
   roof/tower massing per nomination (see sculpt.py comments for dimensions).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.6 m / total 8.2 m from nomination form,
stated dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

5. Fix round (stage-5, judge HELD 2.80): merged main-house/wing/garage masses subordinated -- lowered (3.1/2.9/2.6 m eaves), narrowed, split into wing + far garage, and rendered in muted roof material -- so the white 2-story 3-bay annex is unmistakably the modelled building; footprint extent still hinted. Annex identity strengthened with gable louvers, corner pilasters and door transom. Regression/detail: annex 3-bay facade, shutters and smaller upper windows unchanged/regular; merged-mass windows reduced to subordinate scale. Merged-footprint identity remains assumptive/flagged.

## Judge reviews

# Judge review — 83001131 Hansen's Annex
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Subordinate merged main-house/garage mass so 3-bay annex is the modelled building
footprintProblem: merged
Annex facade itself is right: 3 bays, center door/sidelights, smaller upper windows, shutters, central chimney.
Merged annex+main house+wing+garage footprint dominates; long garage mass overwhelms the annex in render.
Identity assumptive on merged complex — footprint fit below bar.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged main-house/wing/garage footprint still dominates plan extent
footprintProblem: merged
Merged masses lowered, narrowed, split and muted so the white 3-bay annex with louvers, pilasters and transom is the modelled building.
Annex facade rhythm unchanged; identity remains assumptive on the merged complex. Improvement +0.20 over prior 2.80; HELD on footprint.
