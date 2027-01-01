---
nrhp_ref: '71000662'
name: White House of the Chickasaws
state: oklahoma
county: johnston
city: Emet
address: NW of Emet
gers_id: 4a566ef8-5680-446c-904c-d6f1e1da3f28
overture_version: 4
status: finished
held_reason: null
lon: -96.54605828
lat: 34.20858045
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000662
sculpt: sculpt.py
anchor:
  lon: -96.54605828
  lat: 34.20858045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b56be7a0f02258c05826570cb21a41408b5f67f9f02258c07a3881e9b41a41404f136c12f22258c086e63a8db41a41404337a04af22258c09d7ef55db61a4140d1196206f42258c07347ffcbb51a4140f437fcc9f32258c0c8c15bd6b31a4140f4064e6cf42258c0279c82a1b31a41402418bd09f42258c076734c71b01a4140b3be373cf32258c08e113fb5b01a4140ad742d10f32258c0a6875748af1a41401f926b54f12258c0d0be4ddaaf1a41400795b88ef12258c0b1cd7cbdb11a4140b56be7a0f02258c05826570cb21a4140
  bbox:
  - -96.5461684
  - 34.2084742
  - -96.5459368
  - 34.2086904
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 71000662 — White House of the Chickasaws

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: awaiting independent judge; porch/wings simplified within footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1895 gingerbread 1-story frame house, encircling front porch with ornamental walnut woodwork, center section 4 rooms S-N flanked by 2-room wings, breezeway enclosed c.1904 with attic bedroom/bath, two ornate fireplaces. Photo 1 (front from SSW): white siding, wraparound porch on slender columns with lattice skirt, hipped main roof, central pyramidal-roof dormer, tall narrow windows.

## Match decision

Chosen GERS `4a566ef8-5680-446c-904c-d6f1e1da3f28` v4, score 90.0, dist 0.0 m,
area 327.8 m², sources Microsoft ML Buildings. score 90 point-in-footprint, area 327.8m2, margin 79.8; footprint 20x23m contains house+porch.
Anchor = footprint ring vertex-mean (-96.54605828, 34.20858045), never the NRHP point
(-96.54607178699996, 34.20857427900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8,8] v[-8,9] m, u at 12.8°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

5. Judge fix (stage 5): encircling porch continued east with rail/columns, centre/wing breaks, gingerbread frieze, pyramidal dormer cap. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 3.6 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — johnston/71000662 (independent judge, ok2-0/1 tranche)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: centre-plus-wings plan and encircling porch reduced to one rectangle with S/W porch only; central pyramidal dormer and gingerbread walnut ornament simplified
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

White siding, hipped roof, wraparound-porch suggestion with slender columns/rail/lattice-deck, tall narrow windows, central dormer and two chimneys capture the house at distance. Footprint contains house+porch but model rectangle does not articulate wings/breezeway. Regression/detail: openings regular; dormer silhouette present but not clearly pyramidal, ornament omitted rather than invented.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Encircling porch, centre/wing breaks, gingerbread frieze and pyramidal dormer now read; footprint contains house+porch.
