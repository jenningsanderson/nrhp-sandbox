---
nrhp_ref: '100006071'
name: St. Nicholas Ukrainian Catholic Church
state: delaware
county: new_castle
city: Wilmington
address: 610 South Heald St.
gers_id: e9a90f4d-8ff7-4e33-abb6-9414e6ddc20d
overture_version: 4
status: finished
lon: -75.5447071
lat: 39.727613975
eave_height_m: 6.0
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006071
anchor:
  lon: -75.5447071
  lat: 39.727613975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000067d65240dae252c01e8a027d22dd43408eeacfd9dde252c08834852925dd4340ac5c03b6dee252c0e8d2646b22dd43408448861cdbe252c013e8b8bf1fdd434067d65240dae252c01e8a027d22dd4340
  bbox:
  - -75.5448432
  - 39.7275314
  - -75.544571
  - 39.7276966
publishable: true
held_reason: null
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006071 — St. Nicholas Ukrainian Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate (geometry identical;
2-byte slug difference), pending judge. Status held pending independent judge.

## Evidence

NPS Text PDF (96 pp.) Section 7 read; Photos PDF placeholder, Figure 8 (1958) viewed. Quoted: "one-story, rectangular building with a raised, finished, full basement measures approximately 31' x 71' and was constructed of rusticated cement blocks in 1909"; "stepped brick front gable...faces northwest onto South Heald Street and contains a central oculus window"; "A centered cupola and a small one to either side, each topped by faceted Byzantine-style domes"; vestibule "projecting ten feet"; sides three double 2/2 windows; rear "centered, squared apse". No Mapillary used.

## Match decision

Top candidate chosen (score 90 >= 34): GERS e9a90f4d-8ff7-4e33-abb6-9414e6ddc20d v4,
dist 0.0 m, area 216.9 m2, Overture height 4.0522332191467285, floors None,
name None, evidence ['point-in-footprint', 'dist 0.0m']. Identity confidence: confident — point-in-footprint, area matches 31x71 ft.
NRHP point [-75.54469299999994, 39.72761000000003] (never the anchor). Anchor = footprint ring
vertex-mean (-75.5447071, 39.727613975), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos/log.
3. Materials/refinement: palette/texture, trim, signature features.

Form modelled: Rockface-block nave + orange-brick vestibule, stepped gable with oculus/pilasters/cornice, three arched facade windows, basement door, side double windows + basement small windows, three gilded cupolas with crosses, SW porch/stairs, rear apse + chimney.
Heights: eave 6.0 m, total 13.6 m (see sculpt.py height note).
Render checked with pipeline/render_gltf_png.py; obvious errors fixed
(Parker glass-front/sign cone, St. Nicholas porch steps). Isometric renderer
triangulation shading artifacts remain on large wall planes.

## Uncertainties / footprint problems

Plain rectangle footprint omits apse/porch projections; apse inset inside outline, porch deck extends slightly beyond SW wall line. Anchor unverified.
Cupola/heights from proportions; dome gilding uses orange accent (also brick vestibule); stained-glass colors not modelled.

## Judge reviews

# Judge review — 100006071 St. Nicholas Ukrainian Catholic Church (NJ3, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: The three Byzantine domes are plain orange cones, not the faceted pear/segmented gilded domes on octagonal drums shown in Fig. 8 and Section 7.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — point-in-footprint at 610 South Heald St., footprint area matches the documented 31 x 71 ft church.

Justification: Section 7 + Fig. 8 (1958) checked in cached Text PDF (Photos PDF is a placeholder); candidate rendered to judge-scratch-NJ3/100006071.png and viewed. Massing 4.0: rockface nave, projecting brick vestibule, stepped front gable and three cupolas with crosses read correctly; domes too conical/pointed and the rear squared apse is inset rather than projecting. Openings 4.0: large central arched facade window with smaller flanks, oculus in the pediment, basement door, three double side windows plus basement windows each side, vestibule side doors — regular and as documented. Features 3.5: engaged pilasters, corbeled cornice band, SW porch deck/stairs/columns and rear chimney present; dentil course and drum vents absent, porch crude. Materials 3.5: ashlar rockface block and orange brick vestibule are right in palette, but gilded domes share the brick orange accent and read as terracotta cones. Footprint 3.5: plain rectangle fits the 31x71 ft block; apse/porch projections are omitted/inset and the porch deck extends slightly past the SW wall line, noted but not a match problem.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
