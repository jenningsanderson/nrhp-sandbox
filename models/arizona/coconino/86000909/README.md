---
nrhp_ref: '86000909'
name: House at 720 Grand Canyon Avenue
state: arizona
county: coconino
city: Flagstaff
address: 720 Grand Canyon Ave.
gers_id: fa06a709-67c7-495b-8aec-8b39fd9394ea
overture_version: 2
status: finished
held_reason: null
lon: -111.65789298749999
lat: 35.199442775
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000909
sculpt: sculpt.py
anchor:
  lon: -111.65789298749999
  lat: 35.199442775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b7da1e181bea5bc0ae6f16e5889941405deedd301bea5bc03db4345c899941407abc35551cea5bc0f00280be88994140c8a1348a1bea5bc09efc27c9849941402868ee7c1aea5bc03374475a85994140ecd973991aea5bc05cab3dec859941408285ddc119ea5bc06e72535e86994140283adc581aea5bc0317c444c89994140b7da1e181bea5bc0ae6f16e588994140
  bbox:
  - -111.6579793
  - 35.1993648
  - -111.6578221
  - 35.1995044
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 86000909 — House at 720 Grand Canyon Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text not digitized; Photos PDF = inventory form + photo viewed: House at 720 Grand Canyon Ave, Queen Anne 1895-1901, 1.5 stories, 40x35 ft, wood, stone foundation, asbestos-tile wall sheathing, gable roof asphalt shingles, box cornice, 2/2 double-hung wood windows, central/recessed entry 1-lite/3-panel wood door, hip-roof veranda with wood columns and balustrade, jig-cut brackets at porch, east addition 1901-1910. Photo: steep front gable with paired attic windows, full veranda.

## Match decision

Chosen GERS `fa06a709-67c7-495b-8aec-8b39fd9394ea` v2, score 36.8, dist 3.2 m,
area 138.4 m², margin 14.5 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.65789298749999, 35.199442775), never the NRHP point (-111.65784446099997, 35.19935991500006).
Identity/held flags: awaiting independent judge; text not digitized, inventory-form evidence

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.0×11.0 m modelled block centred
   (OU,OV)=(0.5,0.5) in footprint frame, front (+v) azimuth 180°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

Heights eave 5.2 m / total 8.4 m from documented stories/form
and photo proportion. Wall/roof/accent palette and stucco texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000909 (az6-1, separate critical judge, never sculptor)

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: east addition and unseen elevations are simplified and asbestos-tile sheathing is rendered with a stucco texture/palette approximation
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory form+photo: 1.5-story Queen Anne, steep front gable with paired attic windows, full hip-roof veranda with columns/balustrade/jig-cut brackets, central recessed entry. All legible in render; footprint 138.4 m2 vs documented 40x35 ft (130 m2) fits well. Openings are regular 2/2 rhythm simplified to plain rects.

Regression/detail check: Window regularity good, paired attic windows present; silhouette: veranda hip and brackets correct, no invented dormer/chimney. No complexity without evidence.
