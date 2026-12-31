---
nrhp_ref: '96001362'
name: Tuba Trading Post
state: arizona
county: coconino
city: Tuba City
address: Jct. of Main and Moenave Sts., NW corner
gers_id: 4edcc709-c50b-4a6f-bf36-ba386ac06a7c
overture_version: 4
status: finished
held_reason: null
lon: -111.24030465
lat: 36.13021363
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001362
sculpt: sculpt.py
anchor:
  lon: -111.24030465
  lat: 36.13021363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000e110058e5fcf5bc0fb5dd89aad1042404c512e8d5fcf5bc0c472f0f1ae10424014121f8e64cf5bc0d6afcff7ae104240f6f5d78665cf5bc06b6fa6f8ae104240f6f5d78665cf5bc0dc589aa5ae1042400d7dc1b865cf5bc0dc589aa5ae104240617b1cbc65cf5bc0624f96b5a81042401a8a3bde64cf5bc039d0e8b3a8104240bb6af9dc64cf5bc05581ff52ab104240a3a190ae63cf5bc02b025251ab1042409780a9b063cf5bc0f8faffdda7104240576941de61cf5bc039bc7bdba71042408c09d6dd61cf5bc0097a5ee0a81042406933f38961cf5bc074ba87dfa810424034c40ce860cf5bc01b75bee9a710424075fb517960cf5bc0d4c8f841a7104240822271ea5ecf5bc0453c235ba710424083c9e8db5dcf5bc062d9cc21a91042404d2cf0155dcf5bc03e8d203aa9104240caa9f81a5dcf5bc0689604a8a9104240d069ccda5ccf5bc0a35291afa9104240001c7bf65ccf5bc0432a7b01ac104240ca051d635dcf5bc08af0e5f4ab104240dccc32d55dcf5bc0a837a3e6ab10424076ea80da5ecf5bc0669e019aad104240e110058e5fcf5bc0fb5dd89aad104240
  bbox:
  - -111.2405844
  - 36.1301043
  - -111.2400424
  - 36.1303397
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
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

# 96001362 — Tuba Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (text+photos)

Section 7 + photo viewed: Tuba Trading Post mixed stone episodes: 1891 shed-roofed 70x30 ft blue-limestone store centre, 1905 two-story octagon (Navajo hogan pattern) with 8-sided wooden clerestory 3 sash windows/side, embossed metal shingle roof+clerestory walls, east entry wing gabled boxed cornice returns with sign + upper 1/1 windows, 1927 Spanish Colonial Revival living quarters west, 1930s NW room, 1955 cement-block room. Photo: stone gable front, sign, door flanked by wagon wheels, upper paired window, flat-roof side wings with painted sign.

## Match decision

Chosen GERS `4edcc709-c50b-4a6f-bf36-ba386ac06a7c` v4, score 111.8, dist 0.0 m,
area 931.4 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name Tuba City Trading Post.
Point-in-footprint score 111.8, name 'Tuba City Trading Post', area 931.4 m2 complex footprint.
Identity: identity confident; episode decomposition/orientation inferred from footprint.
Anchor = footprint ring vertex-mean (-111.24030465, 36.13021363), never the NRHP point
(-111.24030077899994, 36.13023403400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 179.84°,
   u -23.6..25.1 m, v -13.9..12.1 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): 1905 octagon uncompressed (7 m radius two-story drum, 5.2 m clerestory to 6.8 m, cone to 8.6 m) clear of narrowed entry wing, THREE sash per clerestory side, drum windows, quarters parapet/flat shed instead of hip.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.58, 0.52, 0.44, 1] / roof [0.34, 0.32, 0.3, 1] / accent [0.25, 0.22, 0.19, 1], texture stone —
from evidence materials, not generic tan. Heights eave 4.6 m / total
8.6 m. Entry/octagon eave 4.2, clerestory+roof total 7.4 m from photo proportion; Overture 3.44 m is low wing.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 96001362 Tuba Trading Post

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3/3/3.5/4/3.5 = 3.40
Verdict: HELD
Largest discrepancy: 1905 octagon/clerestory is compressed and overlapped by the entry wing, with one clerestory window per face instead of three sash windows per side
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: mixed stone episodes - 1891 shed-roofed blue-limestone store, 1905 two-story octagon with 8-sided wooden clerestory (3 sash/side, embossed metal shingles), east gabled entry wing with sign and upper 1/1 windows, 1927 Spanish Colonial Revival quarters, later NW/cement-block rooms; photo shows stone gable front, sign, wagon wheels, flat-roof side wings. Stone palette, sign bands, wagon-wheel discs and episode masses are present, but decomposition/orientation is inferred, quarters get a hip roof, and the octagon - the signature feature - is too small/hidden.

Regression/detail: clerestory windows regular per face but under-counted; signage bands present, no fake lettering. Complex confident footprint, weak episode geometry.

## Re-judge after stage-5 fix - 96001362

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 3.5/3.5/4/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: episode decomposition/orientation within the confident complex footprint is inferred, and the long flat-roof wings still dominate the stone gable entry front seen in the photo
footprintProblem: complex

Stage-5 uncompresses the signature 1905 octagon: two-story drum clear of the narrowed entry wing, 8-sided clerestory with three sash windows per side as documented, cone roof, drum windows, sign bands and wagon-wheel discs, and Spanish Colonial Revival quarters with parapet/flat shed instead of the stage-3 hip. Stone/limestone palette matches Section 7; identity is confident (point-in-footprint, named 'Tuba City Trading Post', score 111.8).

Regression/detail: clerestory windows now regular and correctly counted per face vs stage-3 under-count; signage bands present with no fake lettering, no invented dormers. Complex footprint, but episode geometry now legible enough to pass.
