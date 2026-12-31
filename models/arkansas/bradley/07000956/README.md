---
nrhp_ref: 07000956
name: Hermitage City Hall and Jail
state: arkansas
county: bradley
city: Hermitage
address: 112 S. Oak St.
gers_id: c613ec6c-5988-4cf2-8c40-61be1a822e31
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -92.17338298
lat: 33.45097138
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000956.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000956.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000956
sculpt: sculpt.py
anchor:
  lon: -92.17338298
  lat: 33.45097138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000769208e8190b57c0baed8c00b8b94040a1ec7772170b57c0e39a4c26b8b94040e2c4fc81170b57c0b28009dcbab94040ed0a22f7190b57c0f41373b5bab94040769208e8190b57c0baed8c00b8b94040
  bbox:
  - -92.1734598
  - 33.4509278
  - -92.1733061
  - 33.451015
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 4.1
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000956 — Hermitage City Hall and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

c.1945 small rectangular Plain-Traditional city hall & jail, large yellow brick, continuous brick foundation, gable roof asphalt shingles with exposed rafter tails and rectangular false front on east front. Front: wood door (3 recessed panels below, 3 vertical panes above), small shed-roof porch on two metal posts, concrete step/sidewalk, rectangular screened attic vent above entrance. Front portion 3/1 double-hung wood windows: two each on south and north sides toward front, wire mesh. Rear jail portion: no side fenestration, rear/west two barred window openings, wood-board gable with rectangular louvered vent. Photo viewed (false front, side windows).

## Match decision

Chosen GERS c613ec6c-5988-4cf2-8c40-61be1a822e31 v4, score 31.7, dist 8.3 m, area 127.5 m2, sources Microsoft ML Buildings. nearest 8.3 m, score 31.7, margin 27.0 over next candidate 35.3 m north; 14.0x9.2 m rectangle east front to Oak St fits small hall/jail. Assumptive identity_held, confidence moderate-high. Overture height 2.62 m disregarded (false front/gable taller in photo).
Anchor = footprint ring vertex-mean (-92.17338298, 33.45097138), never the NRHP point (-92.17354290999998, 33.45091091000006).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u at 2 deg east, v north; false-front parapet east, gable ridge u behind it, porch posts/shed roof, barred rear windows as dark openings stage 3.
Heights eave 3.4 m / total 5.4 m inferred from storeys/photo proportion (Overture height: 2.618291139602661). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 07000956 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4.5/4/4/4/4 = 4.1
Verdict: PASS
Largest discrepancy: false front reads as a low slab and could rise more decisively above the eave as in the photo
footprintProblem: none

Small rectangular yellow-brick hall/jail, east false front, gable roof behind it, shed entry porch on metal posts, front door/attic vent, two front-portion side windows and blank rear jail sides with two rear openings all match text and photo. Barred rear windows are plain dark openings and rafter tails are only a band. Identity_held in README (assumptive nearest 8.3 m, score 31.7). Regression/detail: regular openings, no invented chimney/dormer/signage; silhouette correct.
