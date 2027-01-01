---
nrhp_ref: '00000107'
name: Cumming Public School--Cumming High School
state: georgia
county: forsyth
city: Cumming
address: 101 School St.
gers_id: eba0ec8b-c106-458f-868c-88452844eb41
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.13684167
lat: 34.20819294
eave_height_m: 4.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000107
sculpt: sculpt.py
anchor:
  lon: -84.13684167
  lat: 34.20819294
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005bc0bae0c20855c021bc2cdca81a41400c170335c60855c086afaf75a91a4140b85dc367c60855c0a530ef71a61a414011a62897c60855c0e859ff9da31a4140ad2b0bcbc40855c05943f34aa31a414060329fbdc40855c0769e1d15a41a41409c95a3b6c30855c053f64ce5a31a41400eb3e1fac10855c017de9b95a31a41407ae2395bc00855c05943f34aa31a41406fc78ad0be0855c0eea6a503a31a4140f2608bddbe0855c0660b523aa21a41404c6a0d4abd0855c0d1ef56f1a11a41407c7b7ce7bc0855c06f4507c9a71a41409812ee3ac00855c0d4388a62a81a41403f9c76e7bf0855c0a1fe6959ad1a4140024a438dc20855c08341e3d3ad1a41405bc0bae0c20855c021bc2cdca81a4140
  bbox:
  - -84.137121
  - 34.2080671
  - -84.1365298
  - 34.2084298
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000107 — Cumming Public School--Cumming High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/2/2/3/4 = 2.80 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

1927 one-story red-brick elongated H-plan school, utilitarian with Gothic Revival details, cross-gable asphalt-shingle roof, stone Gothic hood/parapet around recessed double-door front entrance (infilled vestibule), 2/2 metal windows in original openings, brick foundation, added exterior chimney, large auditorium rear center. Photo 1 long front with central entrance viewed.

## Match decision

Chosen score 90 point-in-footprint, dist 0, area 1205.0m2, margin 90. Outline = south main bar with recessed front center + rear-center auditorium projection; modelled as end wings + central bar + rear auditorium, not full rectangle.
Chosen GERS `eba0ec8b-c106-458f-868c-88452844eb41` v2, score 90.0, dist 0.0 m,
area 1205.0 m², Overture height 6.051584243774414, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident point-in-footprint.
Anchor = footprint ring vertex-mean (-84.13684167, 34.20819294), never the NRHP point [-84.13682898399998, 34.20817656300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -6.2°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): front windows rebuilt on actual wing (4+4) and recessed centre (10) planes at larger 1.55x3.0 m 2/2 size, stone Gothic hood/parapet entrance surround enlarged full-height with double Gothic openings and entrance cross-gable, wing gable Gothic vents added.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: H-plan simplified to outline bars; outbuildings not modelled.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 00000107 (Georgia j-ga12, independent judge, local only)

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: long front window rhythm is sparse/tiny and stone Gothic hood/parapet entrance is token, cross-gable roof reads as plain slabs
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Elongated one-story red-brick H-plan mass with end wings, recessed front centre and rear auditorium projection reads against Photo 1 and the 1,205 m2 outline. Documented 2/2 metal windows in original openings, recessed double-door vestibule and Gothic Revival detail are under-modelled; added chimney is minor. Brick palette right in code. Point-in-footprint match (90.0) secure; H-plan simplification flagged, outbuildings absent.
Regression/detail check: Windows regular but too few/small; no signage/dormers invented. Survey front bays and enlarge entrance hood.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Front window rhythm is improved on the wings, but the stone Gothic hood/parapet entrance and entrance cross-gable remain token at the centre and centre-front windows are clipped by merging dark roof slabs.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (1927 one-story red-brick elongated H-plan school, cross-gable shingle roof, 2/2 metal windows in original openings, stone Gothic Revival front entrance with parapet-shaped hood, recessed double-door vestibule, rear-centre auditorium, added exterior chimney, brick foundation) and viewed Photo 1. Fresh render /tmp/rj-ga12/00000107-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — end wings, recessed centre and rear auditorium projection read against the 1,205 m2 outline; cross-gable roofs merge into dominant dark slabs. Openings/bays 3 — larger windows on actual wing/centre planes read on wings and part of centre, left-centre rhythm clipped/blank. Features 2 — Gothic surround, double Gothic openings, cross-gable and wing vents are coded but entrance does not read as the identity feature in render. Materials/color 3 — red-brick/dark shingle palette right in code, washed pale. Footprint fit 4 — point-in-footprint match (90.0) secure; H-plan simplification and absent outbuildings flagged.
Regression/detail check: Windows regular where visible, no signage/dormers invented. Next fix: enlarge/clarify Gothic entrance surround and centre-front bays, and separate cross-gable roof planes.
