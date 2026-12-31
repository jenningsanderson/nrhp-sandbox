---
nrhp_ref: '03001454'
name: Mt. Olive Rosenwald School
state: arkansas
county: bradley
city: Mt. Olive
address: Bradley Rd. 45
gers_id: a2c99739-534e-414d-8a17-9a2d8b4c4d30
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -92.05951895
lat: 33.42835992
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001454
sculpt: sculpt.py
anchor:
  lon: -92.05951895
  lat: 33.42835992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006116da39cd0357c01a87fa5dd8b640404e8b0b51cf0357c08c14cac2d7b640401fc25323cf0357c0a42ebe0dd6b640401d9fda2ad20357c0d49eed2cd5b64040a7ca9cd3d10357c0714111e6d1b6404061cb8690ce0357c076887fd8d2b64040de1a7d71ce0357c0539e2facd1b6404038c8da95cc0357c0ac59c235d2b640406116da39cd0357c01a87fa5dd8b64040
  bbox:
  - -92.0597026
  - 33.4282737
  - -92.0593619
  - 33.428478
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 03001454 — Mt. Olive Rosenwald School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

1927 one-storey T-shaped frame Rosenwald school, weatherboard, concrete foundation, gable roof asphalt shingles (standing-seam metal on part of auditorium wing), Colonial Revival. Front/east symmetrical facade: recessed porch with front-facing gable (vertical siding, cornice returns, octagonal attic vent) on two square posts, pair of panel doors flanked by 6/6 windows and benches, two 2/2 replacement windows each side. Classroom side-gable section north/south: two groups of three large windows each, rectangular louvered gable vents, cornice returns. Rear auditorium wing: three groups of three large windows each side, side entrances with steps and shed awnings on knee braces, rear gable vent, no rear fenestration. Photo of gable end viewed.

## Match decision

Chosen GERS a2c99739-534e-414d-8a17-9a2d8b4c4d30 v4, score 32.6, dist 7.4 m, area 443.7 m2, sources Microsoft ML Buildings. nearest 7.4 m, score 32.6, margin 32.6 over 156.7 m2 neighbour 65.8 m NE; ML outline is a clear T (classroom block east, auditorium wing west) rotated ~10 deg, west of Bradley Rd 45 as described. Assumptive identity_held per brief, confidence moderate-high.
Anchor = footprint ring vertex-mean (-92.05951895, 33.42835992), never the NRHP point (-92.05940363999997, 33.428215926000064).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u at 10 deg (east-ish), classroom block u=1..13 v=-10..11 side-gable ridge v, auditorium wing u=-16..2 v=-6..5 gable ridge u, recessed front porch + front gable stage 3. Weatherboard colour inferred pale (B/W photo), window replacements modelled at original tall size per outline evidence.
Heights eave 3.6 m / total 6.2 m inferred from storeys/photo proportion (Overture height: 5.115149021148682). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 03001454 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4/3.5/3.5/3.5/4 = 3.7
Verdict: PASS
Largest discrepancy: front porch is modelled as a protruding gabled canopy rather than the documented recessed porch
footprintProblem: none

T-plan classroom block + auditorium wing, gable roofs, front gable with disc vent, grouped large side windows and side entrances/awnings match Section 7 and the west-facade photo. Window groups are a little evenly spaced rather than three tight groups of three, and the standing-seam portion of the auditorium roof is not distinguished. Identity is identity_held in the README (assumptive nearest, score 32.6) although the ML T-outline is convincing. Regression/detail: regular tall windows, octagonal vent simplified to disc, no invented chimneys/dormers.
