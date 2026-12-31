---
nrhp_ref: '02000173'
name: Rock Island Passenger Station
state: oklahoma
county: jefferson
city: Waurika
address: 105 S. Meridian
gers_id: ec4c1a05-2575-4aae-bc98-3d0ac96a47ec
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.99931183
lat: 34.16281463
eave_height_m: 5.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000173
sculpt: sculpt.py
anchor:
  lon: -97.99931183
  lat: 34.16281463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000f7860cf57f58c0715ef7b1dd144140a5773b0cf77f58c03632d989dc144140fa0b3d62f47f58c024aa0194d0144140ef66576bf27f58c0302471a0d114414000f7860cf57f58c0715ef7b1dd144140
  bbox:
  - -97.9994536
  - 34.1626153
  - -97.9991711
  - 34.1630156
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

# 02000173 — Rock Island Passenger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting judge. No judge scores claimed.

## Evidence

Rock Island passenger station: one-story red brick, side-gabled red clay tile roof of varying heights, central bay about 49x30 ft taller with steeply pitched parapets and arched triple upper windows, longer south bay about 91x26 ft, cast stone sills/keystones/stringcourse, green eaves/gutters, freight doors in baggage area, multiple track-side entries, painted logo/name plates. Photo viewed (long track/street elevation). Frame u along NW-SE length, +v track side.

## Match decision

Chosen candidate 0 score 50.8 dist 3.4m area 506.9m2 name-sim Rock Island Depot Museum, margin 48; rotated footprint length fits central+south bays. Chosen GERS `ec4c1a05-2575-4aae-bc98-3d0ac96a47ec` v2, score 50.8, dist 3.4 m, area 506.9 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-97.99931183, 34.16281463), never the NRHP point (-97.99939455799995, 34.16275981200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle -54.2°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 3/3/3/4/4 HELD): narrowed to documented central 49x30ft and south bay 91x26ft widths, lowered eaves/roof pitch (eave 5.4m/total 7.4m), parapets/band/nameplate refitted.

Heights eave 5.4 m / total 7.4 m from story count and photo proportion. Palette wall [0.55, 0.32, 0.27, 1], roof [0.62, 0.3, 0.22, 1], accent [0.25, 0.35, 0.3, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 02000173

Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: model widths (central ~12m, south bay ~10m) exceed documented 49x30ft central and 91x26ft south bay widths, making roofs too steep/tall vs low photo profile
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Name-similar match strong (50.8, 3.4m), red brick/red tile, taller central bay with parapet slabs and arched upper windows, freight/track doors present. Narrow to documented widths within footprint and lower pitch. Regression/detail: openings regular; chimney and name plate plausible, lettering absent; parapet slabs across gable ends are crude.
