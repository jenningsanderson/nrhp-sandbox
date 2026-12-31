---
nrhp_ref: 72000106
name: Wyman Tavern
state: new-hampshire
county: cheshire
city: Keene
address: 339 Main St.
gers_id: a31b155d-f220-4a54-a574-305fee1c34b4
overture_version: 1
status: finished
lon: -72.27757077
lat: 42.92500043
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000106
sculpt: sculpt.py
anchor:
  lon: -72.27757077
  lat: 42.92500043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f5392d2ec41152c019f730c566764540bf68ead0c41152c0964627a6667645409bee2bc5c41152c0e4874a236676454042d4d8b9c41152c085c7c8a36576454036e49f19c41152c00778d2c2657645401f74bff9c31152c0322bca5b64764540027bf1eac11152c061399dbf6476454079211d1ec21152c0a2da3bfe66764540cc4d8a45c21152c0eefb81bc687645402a08d451c41152c0bfedae5868764540f5392d2ec41152c019f730c566764540
  bbox:
  - -72.2776377
  - 42.9249377
  - -72.2774608
  - 42.9250713
publishable: true
held_reason: null
footprint_problem: too-small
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

# 72000106 — Wyman Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1762 2.5-story frame colonial/gambrel-pitch roof, central chimney, 9 rooms, 1-story ells N+S (1822), rear carriage sheds, shuttered pediment-capped windows, columned Greek Revival entry. Photo 1 viewed: 5-bay east front, center door+porch, 4 windows/level flanking.

## Match decision

CONFIDENT: a31b155d named 'Wyman Tavern Museum' 148.6m2 score46.4 dist12.9m. Rejected c414a6d8 Keddy House 571m2 (wrong name/size, nearer point) and af9b5a2a unnamed strip.
Chosen GERS `a31b155d-f220-4a54-a574-305fee1c34b4` v1, score 46.4, dist 12.9 m,
area 148.6 m², name Wyman Tavern Museum, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-72.27757077, 42.92500043), never the NRHP point
(-72.27774663699995, 42.92511744900003).

## Model / stages / heights

1. Massing: footprint-rooted main block/roof form per nomination (u at 14°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/columns/steps, cupola/tower as documented.

Heights eave 5.8 m / total 8.8 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm; gaps flagged
in match decision. Mapillary not used — NPS text/photos were sufficient
(Hutchinson photos are in its Text PDF; its Photos PDF is not digitized).

Stage 5 (fix, = candidate): true gambrel roof profile (steep lower + shallow upper slopes with gable-end infill) replacing plain gable; 1822 1-story north and south ells added -- they extend beyond the main-block-only footprint fragment, which excludes them (fragment documented, ells modelled at documented form); shuttered pediment-capped front windows added.

## Judge reviews

# Judge review — 72000106 Wyman Tavern
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Gambrel-pitch roof is modelled as a plain gable and the 1822 one-story north/south ells are missing — rebuild roof profile and add ells or document footprint exclusion.
footprintProblem: fragment
5-bay east front, center door with small columned Greek Revival entry, central chimney and white clapboard/dark roof match the photo; named footprint match is confident.
Openings are regular two-level sash, but shuttered pediment-capped window trim is absent.
Footprint (149m2) covers essentially the main block only, so ells/carriage sheds fall outside it — fragment, not wrong building.
Detail pass: no invented dormers/cupola; roof silhouette is the main discrepancy.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: 1822 ells extend beyond the main-block-only footprint fragment, so their placement is documented-form but not footprint-verified; central chimney/foundation read black rather than brick.
footprintProblem: fragment
Improvement vs prior 3.40: true gambrel profile (steep lower, shallow upper slopes with gable-end infill) replaces the plain gable, 1-story north/south ells and rear carriage shed added, shuttered pediment-capped front windows regular with no regression.
Named footprint match is confident and the 5-bay east front, centre door with columned Greek Revival entry and white clapboard/dark roof match the photo; pass bar met despite the fragment.
