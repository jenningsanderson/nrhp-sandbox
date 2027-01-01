---
nrhp_ref: '86001356'
name: Lundring Service Station
state: minnesota
county: yellow_medicine
city: Canby
address: 201 First St. E
gers_id: 0981af2d-3209-4928-a4da-5a2592b9afcb
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 14.5m score25.5'
lon: -96.27542707
lat: 44.70763375
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001356
sculpt: sculpt.py
anchor:
  lon: -96.27542707
  lat: 44.70763375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0481e3e9f1158c0f0f15366945a4640c08a9d3aa01158c07e4adfb5955a46408f2edbf3a11158c0cdd9f115935a4640c58cf0f6a01158c03e8166c6915a4640c0481e3e9f1158c0f0f15366945a4640
  bbox:
  - -96.2755098
  - 44.7075737
  - -96.2753444
  - 44.7076938
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 14.5m score25.5'
  sculptor_agent: 3a7b7c8e-76aa-44ba-a64b-f5df94ceb460
  judge_agent: b07b229b-cf9f-406c-9d57-f13fcc00b429
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001356 — Lundring Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926 Sinclair English Cottage station, NE corner 1st St/Oscar Ave, angled main facade SW; one-story woodframe, stucco walls, brick base; low-pitched jerkinhead gable roof, irregular wood shingles curving at eaves simulating thatch; gabled canopy on two square piers extending SW over pumps, eyebrow dormer with fanlight atop canopy; SW+SE facades each round-arched door with hanging lamp + round-arched 6/6 sash; main facade three round-arched windows; SE small arched attic window with shutters + window box; concrete chimney brick top at south corner rear; 1960 two-bay flat-roof concrete-block stucco addition north. NPS Section 7 read, Photos viewed.

## Match decision

Chosen GERS `0981af2d-3209-4928-a4da-5a2592b9afcb` v4, score 25.5, dist 14.5 m,
area 79.6 m², sources Microsoft ML Buildings. Assumptive nearest: score 25.5, dist 14.5m, 79.6m2 angled rectangle 12.2x6.5m matching angled SW-facing cottage station; larger 610m2 neighbour rejected (oversize commercial block). Identity held flag.
Anchor = footprint ring vertex-mean (-96.27542707, 44.70763375), never the NRHP point
(-96.27517112799995, 44.707694712000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 46.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as documented; lettering not modelled.

Original 1926 station only: jerkinhead-approx hip/gable thatch roof, SW canopy on piers with eyebrow dormer, arched openings, brick base band, chimney. Green trim from colour descriptions/photos of restored station. Heights eave 3.4 m / total 5.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (MN SHPO PDF for Coin School) were sufficient.

## Judge reviews

# Judge review — 86001356 Lundring Service Station

Independent judge (separate from sculptor), stage-3 candidate render compared with nomination Section 7/photos in cache-mn8. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3.0/3.5/3.0/2.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: Low jerkinhead thatch-simulating roof with curved eaves renders as a huge flat brown slab, and the brick base is rendered green.
footprintProblem: unsure-match

Evidence: 1926 Sinclair English Cottage station, angled SW facade, stucco, brick base, low jerkinhead roof with irregular shingles curving at eaves, gabled pump canopy on two square piers with eyebrow dormer/fanlight, round-arched doors and 6/6 sash on SW/SE, three arched main windows, SE attic window/shutters/window box, chimney; 1960 two-bay flat-roof addition north is omitted from model.
Massing/roof: one-storey cottage + canopy massing recognisable, but roof pitch/jerkinhead ends and thatch curve absent; canopy roof merges into main slab.
Openings/bays: arched openings are the strongest element and counts broadly follow text; arches read oversized/green.
Features: canopy piers, eyebrow dormer, chimney, window box attempted; hanging lamp, shutters and 1960 addition missing/not legible.
Materials/colour: cream stucco right, roof too uniform dark brown, green base/doors contradict brick base (green trim inference over-applied).
Footprint fit: assumptive nearest 79.6 m2 angled rectangle at 14.5 m, score 25.5; angle/size converge but identity not proven, hence unsure-match. Model canopy extends beyond footprint, as pumps canopy should, but that extent is unverified.
Regression/detail check: arched windows regular; eyebrow dormer is a generic dormer, not eyebrow/fanlight; no signage modelled (Sinclair lettering absent, acceptable if noted). Fix roof form and brick base first.
