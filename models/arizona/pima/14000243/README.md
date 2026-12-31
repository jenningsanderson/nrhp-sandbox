---
nrhp_ref: '14000243'
name: U.S. Inspection Station--Sasabe, Arizona
state: arizona
county: pima
city: Sasabe
address: AZ 286
gers_id: a6a662fa-1ab9-45c1-ab9b-011f8c813946
overture_version: 3
status: finished
held_reason: null
lon: -111.54424885
lat: 31.48325807
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000243
sculpt: sculpt.py
anchor:
  lon: -111.54424885
  lat: 31.48325807
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a55f6c6bd5e25bc0dd1f949cb87b3f400a6af816d6e25bc078cab447b97b3f40b0abc953d6e25bc0732d5a80b67b3f4016ea9f96d5e25bc00e0cc5c2b57b3f40f8d0f4c8d5e25bc03fb03e79b37b3f402ed3e583d4e25bc0d4d17135b27b3f40d58a8054d4e25bc0623e6a5db47b3f404cbe7e2dd4e25bc07a522635b47b3f4076e107e7d3e25bc013398e69b77b3f402e32a605d4e25bc0012ac187b77b3f4028e89bd9d3e25bc0d1292389b97b3f40c3781739d5e25bc0007a75e9ba7b3f40a55f6c6bd5e25bc0dd1f949cb87b3f40
  bbox:
  - -111.5443315
  - 31.483188
  - -111.5441803
  - 31.4833208
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000243 — U.S. Inspection Station--Sasabe, Arizona

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1937 Colonial Revival brick inspection station, side-gable asphalt roof, 5-bay symmetrical front, centered 10-light door+transom, paired outer windows, front-gable porte-cochere paired square columns lunette vent, brick chimneys splitting both side elevations, rear 3-bay shed dormer. Section 7 read.

## Match decision

Chosen GERS `a6a662fa-1ab9-45c1-ab9b-011f8c813946` v3, score 36.9, dist 3.1 m,
area 128.6 m², sources OpenStreetMap, evidence ['dist 3.1m'].
score36.9 dist3.1m area129m2 incl porte-cochere; fits 3-bay station.
Anchor = footprint ring vertex-mean (-111.54424885, 31.48325807), never the NRHP point
(-111.54416679299999, 31.483215520000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12×8.5 m modelled mass on footprint axes
   (u at -20.2°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.8 m / total 6.0 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 14000243 U.S. Inspection Station--Sasabe, Arizona

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: porte-cochere columns/roof extend well beyond 129 m2 footprint and upper gable-end windows are unverified; front symmetry otherwise strong
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Side-gable asphalt roof, symmetrical paired outer windows with centered door, front-gable porte-cochere on paired square columns with lunette/disc vent, brick chimneys splitting both side elevations and rear 3-bay shed dormer all match Section 7. Brick/asphalt palette from sculpt.py correct (render washes walls pale).

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.
