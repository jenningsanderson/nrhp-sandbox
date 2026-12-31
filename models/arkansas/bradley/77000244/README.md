---
nrhp_ref: '77000244'
name: Warren and Ouachita Valley Railway Station
state: arkansas
county: bradley
city: Warren
address: 325 W. Cedar St.
gers_id: dd692f48-f100-447b-b733-7bea3e9a7fad
overture_version: 4
status: finished
held_reason: null
lon: -92.06813855
lat: 33.61522588
eave_height_m: 6.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000244
sculpt: sculpt.py
anchor:
  lon: -92.06813855
  lat: 33.61522588
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000386ff7cd580457c05d2e8782bece4040d278d8fa580457c02cfa9eecc1ce40402e7d9ef55f0457c097f848efc0ce40409373bdc85f0457c0346d5a84bdce4040386ff7cd580457c05d2e8782bece4040
  bbox:
  - -92.0683569
  - 33.6151586
  - -92.0679202
  - 33.6152931
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000244 — Warren and Ouachita Valley Railway Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

Warren & Ouachita Valley Railway Station, 325 W Cedar, rebuilt 1911 after fire. Two-storey frame section with hip roof, shed-roof dormers front and side, rectangular shingles, paired windows plain trim, one-storey porch roof across facade on brackets covering twin entries, projecting one-storey three-sided bay on north elevation, sign. Long one-storey warehouse/freight section with gable roof extending over loading docks alongside, bracketed eaves. Photo viewed: 2-storey hip-roof depot west, long low freight shed/dock east, arched windows on bay end.

## Match decision

Chosen GERS dd692f48-f100-447b-b733-7bea3e9a7fad v4, score 90.0, dist 0.0 m, area 458.4 m2, sources Microsoft ML Buildings. point-in-footprint score 90, no other candidate within 258 m; 39.6x11.6 m long rectangle rotated -5 deg = depot + freight warehouse. Identity high.
Anchor = footprint ring vertex-mean (-92.06813855, 33.61522588), never the NRHP point (-92.06822304499997, 33.615240991000064).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u at -5 deg along long axis, v north-ish; 2-storey depot u=-20..-6 hip roof/dormers, warehouse u=-6..20 gable + dock porch south, bay north stage 3. Wall colour inferred pale frame (B/W photo).
Heights eave 6.5 m / total 9.0 m inferred from storeys/photo proportion (Overture height: 4.1794514656066895). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 77000244 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/3.5/3.5/3.5/4.5 = 3.8
Verdict: PASS
Largest discrepancy: north three-sided bay is blank, missing its arched windows, and the freight dock gets a separate flat roof instead of the gable extending over it
footprintProblem: none

Two-storey hip-roof depot west + long one-storey gable freight section east, facade porch roof on brackets, twin entries, paired windows, dormers, dock platform/columns and sign band match the photo and fragments of Section 7 well. Wall colour is inferred pale frame from a B/W photo. Regression/detail: openings regular, dormers are shed-like and correctly placed front/side, no invented chimney; bay fenestration is the detail gap.
