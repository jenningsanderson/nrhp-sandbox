---
nrhp_ref: '84001623'
name: Ames, Henry, House
state: minnesota
county: meeker
city: Litchfield
address: MN 24
gers_id: 6a957794-0aed-4722-b490-1d1cede3ecc7
overture_version: 4
status: finished
held_reason: null
lon: -94.4987571
lat: 45.14847955
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001623
sculpt: sculpt.py
anchor:
  lon: -94.4987571
  lat: 45.14847955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e7a8a3e3ea9f57c0176aa8ac0193464065e42cece99f57c041e955ae019346408e63daede99f57c004c5347804934640228d0a9cec9f57c0b0c6d97404934640c26dc89aec9f57c01193cbda019346405dead621ed9f57c07cd3f4d9019346409eab521fed9f57c0bafd4d83fd924640f3c98ae1ea9f57c0783cd285fd924640e7a8a3e3ea9f57c0176aa8ac01934640
  bbox:
  - -94.4988484
  - 45.1483616
  - -94.4986525
  - 45.1485739
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 84001623 — Ames, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1888-89 two-story cream Litchfield-brick house, high gabled roof, two bays: west three-sided two-story bay window with pedimented gable, fish-scale shingling, lattice tympanum, paired vent windows; east double-door entry flanked by windows, double window above with twin red-brick semicircular hoods, decorative roof gablet; segmental-arched openings hooded red brick; full-width open porch, shed roof on turned posts, spindle frieze, gablet over steps; two brick chimneys; rear frame additions. Photo viewed.

## Match decision

Point-in-footprint score90 dist0 area275m2 (includes rear additions); house modelled at front/south portion, additions as rear lower blocks. Identity confident, subdivision inferred.
Chosen GERS `6a957794-0aed-4722-b490-1d1cede3ecc7` v4, score 90.0, dist 0.0 m, area 274.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.4987571, 45.14847955), never the NRHP point [-94.49873428399997, 45.14844505900004].
Frame 15.38×23.42 m at 180.18°, front at +v, centre offset (-0.53, 1.31).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 6.4 m / total 10.0 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.85, 0.78, 0.62, 1], roof [0.25, 0.24, 0.23, 1], accent [0.55, 0.3, 0.24, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84001623 Ames, Henry, House

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: two-story front bay is a rectangular box, not the documented three-sided bay with pedimented gable/fish-scale shingling
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: two-story cream-brick house, full-width porch on posts, west bay, east entry, red-brick hoods, two chimneys, rear additions. Model has porch/rail/steps, bay windows both floors, arched openings, dormer/gablet, two chimneys and lower rear block within the point-in footprint. Bay geometry, lattice tympanum and fish-scale detail are simplified; porch roof is a plain slab.

Regression/detail check: Window regularity good; no spurious dormers beyond documented gablet/dormer. Silhouette chimneys and porch read correctly; bay shape is the main detail loss.
