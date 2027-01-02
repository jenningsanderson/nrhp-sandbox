---
nrhp_ref: '76000163'
name: Oconaluftee Baptist Church
state: north-carolina
county: swain
city: Cherokee
address: 6 mi. N of Cherokee on U.S. 441 in Great Smoky Mountains National Park
gers_id: 61a80993-ff69-4703-8c28-87f14fbfc263
overture_version: 4
status: finished
held_reason: null
lon: -83.30863683
lat: 35.55343719
eave_height_m: 4.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000163
sculpt: sculpt.py
anchor:
  lon: -83.30863683
  lat: 35.55343719
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000003983270c0d354c093c3cce3d5c6414009e5d8d5bfd354c098f6cdfdd5c641403ee1911dc0d354c0c63ab077dac64140f1fb92e8c0d354c0844b2256dac641404f2f42c2c1d354c0841d1032dac641401a33897ac1d354c0c21957b7d5c64140ebdf9ae0c0d354c0c84c58d1d5c64140c765dcd4c0d354c07568a219d5c64140a97ddf64c0d354c0d49eed2cd5c64140507a956bc0d354c09367a89bd5c6414003983270c0d354c093c3cce3d5c64140
  bbox:
  - -83.3087011
  - 35.5533783
  - -83.3085837
  - 35.5535421
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8243f029-3be0-44d7-8209-f03ef0cb9e83 S1
  judge_agent: f952a8a4-8230-4f17-b189-5644d676edf5 J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000163 — Oconaluftee Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS nomination text read and Photos PDF viewed (north/front view, July 1973). 1912 frame church, white weatherboard, sheet-metal gable roof, main room 50x30 ft, extended 8x8 ft steeple/entry rising ~10 ft above roof, louvered belfry, pyramid cap, lightning rod, seven windows (9/9 steeple, flanking/side 4/4), three doors, central brick chimney. Mapillary not used.

## Match decision

Chosen GERS score 52.9, dist 6.1 m, area 145.3 m2, sole candidate, OSM name 'Smokemont Baptist Church'. Footprint tower protrusion at south end; modelled there and flagged, as nomination orientation wording is ambiguous against footprint.
Anchor = footprint ring vertex-mean (-83.30863683, 35.55343719), never the NRHP point [-83.30860066599996, 35.55359748400008].

## Model / stages / palette / heights

1. Massing: nave block (u 6deg) with gable roof, extended steeple tower with pyramid cap. 2. Openings: tall steeple 9/9, flanking and side sash, tower/back doors. 3. Refinement: louvered belfry openings, tower bands, central chimney, lightning rod, steps. Palette white clapboard, grey sheet-metal roof. Main ridge 7.8 m matches Overture height 7.77 m; tower total inferred.

Gaps/inference are flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 76000163 Oconaluftee Baptist Church (independent judge J1, NC tranche-3)

Scores: 4/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Only two of the three documented doors are modelled (one tower-side door + rear door; text has two doors opening into the extended steeple plus the back door), and the tower sits at the footprint's south end while the nomination calls the south side the back — orientation conflict left unresolved.
footprintProblem: none

Evidence: real NPS nomination text and Photos PDF in cache; judged against Section 7 text in cache-t3-s1/76000163.txt: 1912 frame church, white weatherboard, sheet-metal gable roof, main room 50x30 ft, extended 8x8 ft steeple/entry rising ~10 ft above the roof, top 4 ft louvered belfry, lightning rod, seven windows, three doors, central brick chimney.

Critique (massing/roof, openings/bays, features, materials/color, footprint fit):
- Massing/roof 4: nave 9.0x15.2 m matches documented 30x50 ft almost exactly, gable ridge 7.8 m matches Overture height 7.77 m, extended tower with pyramid cap reads correctly. Tower is 2.8x3.4 m vs documented 8x8 ft (2.44 m square) and cap top 11.15 m is a little high against ~10 ft above the ridge; eave 4.6 m inferred.
- Openings/bays 3.5: seven windows exactly as documented — tall 9/9 in the steeple end, flanking 4/4 pair, two 4/4 on each side — regular and evenly spaced. Doors under-counted (see largest discrepancy); 9/9 vs 4/4 sash patterns not distinguished.
- Features 3.5: louvered belfry band of correct height (~1.2 m = top 4 ft) on three faces, pyramid cap, lightning rod and central chimney all present. Tower trim bands are undocumented, rear belfry face omitted, steps assumed.
- Materials/color 3.5: white weatherboard and grey sheet-metal roof/cap match the nomination; the central chimney is modelled in the white wall material instead of documented brick — the one clear colour error.
- Footprint fit 3.5: sole candidate, score 52.9/dist 6.1 m, OSM name 'Smokemont Baptist Church'; model fills the footprint including its tower protrusion, slightly widening the tower. The south-tower vs text-back-south conflict is an evidence/orientation issue, not a footprint-shape failure, so footprintProblem is none.

Regression/detail check: stage-3 adds belfry openings, bands, chimney and rod — all documented except bands; no irregular complexity. Windows regular, bay rhythm even, no overlapping shapes. Silhouette: pyramid-capped steeple (not a spire/statue), lightning rod, single central chimney, no dormers/signage invented — correct church silhouette. Render viewed; colours judged from sculpt.py.
