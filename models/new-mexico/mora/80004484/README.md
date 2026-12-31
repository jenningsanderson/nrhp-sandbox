---
nrhp_ref: '80004484'
name: Valdez, Narciso, House
state: new-mexico
county: mora
city: Ocate
address: NM 120
gers_id: f9675eeb-f70d-4a8b-ab31-19185d8cdcc1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.048331
lat: 36.17581943
eave_height_m: 4.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004484.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004484.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004484
sculpt: sculpt.py
anchor:
  lon: -105.048331
  lat: 36.17581943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f9e6edbe19435ac0836beee87f164240b299e89818435ac0904df2237e1642400d4ae2f615435ac016951e97821642405397e71c17435ac09f72f15c84164240f9e6edbe19435ac0836beee87f164240
  bbox:
  - -105.0484464
  - 36.1757245
  - -105.0482156
  - 36.1759144
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004484 — Valdez, Narciso, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1895-98 Queen Anne 1.5-story L-plan adobe house, scored plaster imitating masonry, gable roof (one gable truncated, other shingled, now corrugated metal), several chimneys, wood gable dormer, sunburst in all gables, 2/2 windows with plaster lintels/sills, entrance porch at wing intersection with turned posts + sunburst gable, wood sunroom with hip roof above porch. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `f9675eeb-f70d-4a8b-ab31-19185d8cdcc1` v4, score 24.7, dist 15.3 m,
area 185.9 m², name None, evidence ['dist 15.3m'].
REASSIGNED: top candidate (32m2, 6.2x5.3m) rejected as shed/outbuilding; chosen 185.9m2 20.9x8.7m house-scale footprint dist15.3m opposite Strong's Store on NM120, score24.7. Provisional: L-plan not distinct, adjacent similar footprint SE may be part of complex.
Anchor = footprint ring vertex-mean (-105.048331, 36.17581943), never the NRHP point
(-105.04837627299997, 36.17603818400005).
Footprint problem: L-plan/sunroom not distinct; provisional reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.9×8.71 m plan on footprint axes
   (u at 46.0°, front at -v), gable_u roof, eave 4.4 m / total 7.2 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: dormer, porch + sunroom with hip roof, three chimneys, sunburst disc.

Heights: Eave 4.4/total 7.2m 1.5-story gable from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

L-plan restored: main wing + front cross-gable wing with rear notch replaces single long gable; two-story glazed sunroom (dark glass mass, pale sash, hip roof) over entrance porch at intersection; larger dormer, sunburst discs in gables, three tall chimneys to 8.8m, regular 2/2 windows.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Sunroom enlarged in wall material with dark glazing on three faces (no longer small/dark); sunburst discs enlarged with rays; documented 2/2 windows as regular box openings with plaster lintels/sills; dormer pane on its face; plaster trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
