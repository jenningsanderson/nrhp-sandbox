---
nrhp_ref: 78000418
name: Stone School
state: new-hampshire
county: rockingham
city: Newmarket
address: Granite St.
gers_id: ae38cb1f-8166-44fc-b8ab-7dea7d8f4e95
overture_version: 2
status: held
lon: -70.93784335
lat: 43.0790829
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000418
sculpt: sculpt.py
anchor:
  lon: -70.93784335
  lat: 43.0790829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000026a94c3107bc51c03c478902228a454026a6b0f707bc51c0aeac7eb61f8a45400335c69805bc51c0c7c672011e8a4540e5a8ed7005bc51c0560b91781e8a4540a41820d104bc51c01ac5cd041e8a4540aaaae16c04bc51c0eab0c22d1f8a4540980e42e504bc51c0ccc529841f8a4540b00bf5aa04bc51c025afce31208a454026a94c3107bc51c03c478902228a4540
  bbox:
  - -70.9379863
  - 43.0790407
  - -70.9377701
  - 43.0791629
publishable: false
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000418 — Stone School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1841 rectangular random-rubble stone school approx 35x70ft into Zion's Hill (rear three stories, sides/front two), granite quoins, granite belt course/lintels, double window front gable over entrance semi-circular relieving arch, 6/6 sash, two-stage corbelled cornice returns, rake extension, two chimneys, granite steps, small wooden front vestibule, south side door, north fire escape, asphalt roof. Photos: south long side 4 bays, NW/NE corners, white vestibule at gable front.

## Match decision

confident reassignment: REJECTED top 3fe1fd7a 'Stone Church' 366.0m2 (Universalist meeting house, text distinguishes it); chosen ae38cb1f named 'Stone School Museum' 129.2m2 score47.4 dist12.0. Footprint 16.6x8.7m narrower/shorter than text 70x35ft - modelled to footprint, flagged.
Chosen GERS `ae38cb1f-8166-44fc-b8ab-7dea7d8f4e95` v2, score 47.4, dist 12.0 m, area 129.2 m².
Identity: confident (named, Stone Church rejected; footprint smaller than text).
Anchor = footprint ring vertex-mean (-70.937843350, 43.079082900), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at -26°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.
5. Fix round: modelled at documented ~70×35 ft (main 18×10 m + small wooden vestibule, 20.2 m overall) instead of the too-small footprint — scale/footprint discrepancy held and flagged, not hidden; vestibule shrunk with shed roof, hillside rear third story exposed, south side door with hood, north fire escape, granite quoins as alternating blocks, double arched gable window. Awaiting re-judge; held.

Heights eave 7.0 m / total 9.8 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 78000418 Stone School
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Main block modelled 13.1m long (16.6m incl. vestibule) vs documented ~70x35ft (21.3x10.7m); verify footprint scale/rematch before resculpting
footprintProblem: too-small
Section 7/photos: random-rubble stone, granite quoins/belt course/lintels, double gable window under relieving arch, two chimneys, wooden front vestibule, rear three stories into Zion's Hill.
Model has gable massing, 4-bay long sides, arched gable window, bands, corner quoin boxes, two chimneys and white vestibule, but the vestibule is oversized with a hip roof and the hillside three-story rear is only extra window rows on a flat two-story box.
South side door/hood and north fire escape are not clearly modelled; corner accent boxes read as pale piers rather than granite quoins.
Identity is convincing (named Stone School Museum, Stone Church rejected), but footprint area/dims are far below the nomination dims, so footprint fit cannot pass.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Modelled at documented ~70x35 ft it now overshoots the 16.6x8.7 m footprint; verify footprint scale/rematch in latest Overture before accepting placement
footprintProblem: too-small
Building improves on every prior point: small shed-roof vestibule, exposed hillside third story, south door with hood, north fire escape, alternating granite quoin blocks and double arched gable window.
Regression is deliberate and flagged, not hidden: correct documented size breaks footprint fit (3→2), so mean 3.40→3.60 still fails the footprint≥3 bar.
Identity (named Stone School Museum) is not in doubt; scale/footprint is.
