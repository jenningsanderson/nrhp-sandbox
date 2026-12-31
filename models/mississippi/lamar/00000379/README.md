---
nrhp_ref: 00000379
name: Municipal Courtroon and Jail, Old
state: mississippi
county: lamar
city: Sumrall
address: 405 Pine St. at Railroad Ave.
gers_id: 0e04ab3e-baa4-45d0-843c-9a5086641a9a
overture_version: 2
status: finished
held_reason: null
lon: -89.54489
lat: 31.4157212
eave_height_m: 6.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000379
sculpt: sculpt.py
anchor:
  lon: -89.54489
  lat: 31.4157212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000588cbad6de6256c01805662a696a3f40cf04d4e5de6256c0d26d895c706a3f401669e21de06256c0e47c563e706a3f40d5905d0ee06256c02a14330c696a3f40588cbad6de6256c01805662a696a3f40
  bbox:
  - -89.544929
  - 31.4156654
  - -89.544851
  - 31.415777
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
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000379 — Municipal Courtroon and Jail, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1907 two-story white-painted brick jail/courtroom; hip roof; front long facade with external double stair to centered upper courtroom door, centered lower jail door, two tall upper windows and two small barred lower windows; short ends one tall upper + two lower windows; rear four tall upper + four lower barred windows; 13-inch solid brick walls, steel doors/bars. Photos 1-6 viewed.

## Match decision

Chosen GERS `0e04ab3e-baa4-45d0-843c-9a5086641a9a` v2, score 90.0, dist 0.0 m,
area 86.1 m², sources OpenStreetMap, Microsoft ML Buildings. Point-in-footprint score 90.0; 7.1x12.1m two-story block fits. Explicitly reject adjacent named 'Sumrall Municipal Court' (150.4m2, 1 floor, 7.8m west) and Police Department (north) as later municipal buildings, not the 1907 jail.
Anchor = footprint ring vertex-mean (-89.5448900, 31.4157212), never the NRHP point
(-89.54486899999995, 31.415712000000042).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.1×7.1 m frame (u at -90°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 6.8 m / total 8.2 m from nomination/photo
proportion. Held/identity flags: front orientation (east) inferred from photo captions/footprint long axis; judge to verify. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Judge reviews

# Independent judge — Municipal Courtroom and Jail, Old (00000379)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 4
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
footprintProblem: none

Largest discrepancy: External double stair is modelled as two solid black stepped wedges filling the front, where photos show an open metal stair with railings over a recessed lower jail door.

## Evidence comparison

Section 7 (two-story brick, 13-in. walls, steel doors/bars, external stair) and Photos 1-6: front two tall upper + two small lower windows, centered upper/lower doors; short ends one tall upper + two lower; rear four tall upper + four lower barred. Model matches those counts and the low hip roof; white-painted brick/dark composite palette is right. Front (east) orientation is inferred but consistent with north/south short-end captions and the N-S long axis.

## Specific fix instructions

1. Rebuild both stair flights as open stringers/treads with visible railings and a landing, not solid wedges; keep the lower door recessed and readable between them.
2. Add bar/lattice treatment to lower cell windows and a steel-door read at ground level; slim the chimney to the small stack in Photo 1.

## Regression / detail pass

Window regularity/bay rhythm is correct on all four elevations and no invented ornament was added; silhouette (hip roof, small chimney, external stair) matches, stair mass aside.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
