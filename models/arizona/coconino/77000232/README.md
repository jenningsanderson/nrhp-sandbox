---
nrhp_ref: '77000232'
name: Bank Hotel
state: arizona
county: coconino
city: Flagstaff
address: Santa Fe and Leroux St.
gers_id: 66a48f7f-c790-4945-a2b5-e1fa709487b1
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64926094
lat: 35.19787606
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000232
sculpt: sculpt.py
anchor:
  lon: -111.64926094
  lat: 35.19787606
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007d83e5be8be95bc0d58d1c8e53994140e822cf3f8be95bc0da441ca155994140f99859958ee95bc0fd70ebc957994140d57abfd18ee95bc08cbb41b4569941404c80ab868ee95bc069137184569941405eeb9cb08ee95bc051eb47d455994140c9e6aa798ee95bc0e67c0cb1559941408131112590e95bc08a7846b64e994140884270018de95bc0bb78e4b44c99414059ad026b8be95bc00be99557539941407d83e5be8be95bc0d58d1c8e53994140
  bbox:
  - -111.6494229
  - 35.1976534
  - -111.6491241
  - 35.1979916
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000232 — Bank Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Bank Hotel / McMillan Building (photo caption confirms same): two-story stone corner commercial block, arched ground-floor openings, tall upper windows with pedimented heads, wraparound balcony on corner, bracketed cornice with triangular pediment blocks, flat roof behind parapet, bank sign band. Photos viewed; Text PDF not digitized (1p placeholder).

## Match decision

Chosen GERS `66a48f7f-c790-4945-a2b5-e1fa709487b1` v3, score 34.0, dist 6.0 m,
area 591.7 m², name 'McMillan Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 6.0m']. awaiting judge; text not digitized, photo evidence only.
Anchor = footprint ring vertex-mean (-111.64926094, 35.19787606), never the NRHP point [-111.64948240899997, 35.197691906000045].
Modelled rect 25.9×20.2 m on footprint PCA axes (u at -83.1°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 7, sides 6, floors [(0.4, 3.2), (4.4, 6.9)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.68, 0.6, 0.5, 1] / roof [0.35, 0.33, 0.3, 1] / accent [0.45, 0.38, 0.3, 1], texture stone — from documented materials, not generic tan.
Heights eave 7.6 m / total 8.6 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

arched ground-floor openings all elevations; pedimented heads over upper front windows; wraparound balcony front+side legs attached with posts/rails; BANK HOTEL block-letter sign band; floating top pediment tabs removed. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 77000232 Bank Hotel (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: wraparound corner balcony, arched ground-floor openings and pedimented upper windows barely legible; bank sign band absent
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Photo-only evidence (text not digitized). Two-story stone corner block with flat roof/parapet and regular bays matches photos and named McMillan Building footprint at 6m is strong, but bracketed cornice/triangular pediment blocks render as tiny tabs and balcony as a thin detached line.

## Regression / detail check
Balcony/sign elements detached; windows regular X panes, arches missing; no unevidenced chimney/dormer; pediment silhouette weak.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: BANK HOTEL sign band illegible and wraparound balcony/pedimented windows only weakly legible on flat square mass
footprintProblem: none

### Critique
Stage-5 added arched ground-floor openings (legible at corner both views), pedimented heads, attached wraparound balcony legs with posts/rails and sign band, removed floating pediment tabs. Two-storey stone corner block, flat roof behind parapet and stone palette correct; text not digitized, photo evidence only. Balcony is thin, sign reads as black blobs, bracketed cornice/pediment blocks minute.

### Regression / detail check
Floating top tabs fixed vs stage-3; balcony attached. Window rhythm regular, arches evidenced; signage attempted as documented but illegible.
