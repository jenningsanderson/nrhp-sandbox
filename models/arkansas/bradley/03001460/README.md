---
nrhp_ref: '03001460'
name: Warren Post Office
state: arkansas
county: bradley
city: Warren
address: 236 S. Main St. (US 63B)
gers_id: ada3cdee-8103-48e8-ab2d-088cb823994e
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.06460209
lat: 33.61259306
eave_height_m: 5.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001460
sculpt: sculpt.py
anchor:
  lon: -92.06460209
  lat: 33.61259306
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fa3aba5b230457c054b3bdcc66ce4040262834ff1e0457c02b3410cb66ce404091685dfe1e0457c0048e041a6cce4040ca71022e230457c02e0db21b6cce404095d16d2e230457c0becdd1996ace4040d6eb713a240457c0528da89a6ace4040a04bdd3a240457c071f4424b68ce40402fdb4e5b230457c071f4424b68ce4040fa3aba5b230457c054b3bdcc66ce4040
  bbox:
  - -92.0647113
  - 33.612512
  - -92.0643917
  - 33.6126742
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001460 — Warren Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

1935-36 one-storey Colonial Revival brick post office, NW corner Main/Church, essentially square plan with basement, flat roof behind brick parapet with concrete cornice/capping, brick quoins, beltcourse. East front: central entrance with semicircular spider-web fanlight, concrete surround/keystone, broad stairs with metal railings, lamps, two 8/8 windows each side, inscription band above cornice (lettering not modelled), cornerstone SE. South: lobby three 8/8 windows, indented workspace four 8/8 with 4-pane transoms, loading-dock wing with open porch/recessed panel and two 6/6 above. West rear: open loading dock with brick columns, metal posts, flat awning, three bays above (two 6/6 + recessed panel), flanking 8/8 windows. South-facade photo viewed.

## Match decision

Chosen GERS ada3cdee-8103-48e8-ab2d-088cb823994e v2, score 27.2, dist 12.8 m, area 475.3 m2, sources OpenStreetMap, Microsoft ML Buildings. REJECTED point-in candidate 868a38c5 (score 90, 4104 m2 merged block extending 97 m north - not the square-plan post office). Chosen ada3cdee score 27.2, dist 12.8 m south of NRHP point, 475.3 m2, 29.6x17.9 m, east front aligned on Main, south side to Church St, long south elevation matches lobby+workspace+dock bay count. Assumptive nearest defensible <=25 m, identity_held, confidence moderate-high.
Anchor = footprint ring vertex-mean (-92.06460209, 33.61259306), never the NRHP point (-92.06475733699995, 33.61274359400005).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east v=north, block u=-10..19.5 v=-9..9 (anchor vertex-mean skewed east), flat roof/parapet, fanlight disc, quoins/beltcourse/cornice bands, rear dock awning/columns stage 3. Ramp omitted (1995 addition, minor).
Heights eave 5.6 m / total 6.0 m inferred from storeys/photo proportion (Overture height: 5.860014915466309). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 03001460 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/4/2.5 = 3.1
Verdict: HELD
Largest discrepancy: 29.5x18 m elongated block contradicts the documented essentially square plan; lobby/workspace/dock indentations are flattened into one rectangle
footprintProblem: complex

East front with central door, arched fanlight, four flanking windows, inscription band, quoin-like corners, beltcourse/cornice and red brick are recognisable; south elevation has the right total window count. However the chosen footprint/model is a long rectangle, the flat roof is a dark slab rather than roof behind a raised brick parapet, west dock is simplified, north windows are generic, and a chimney appears with no support in the extracted Section 7. Identity_held (reassigned, score 27.2). Regression/detail: windows regular; fanlight is an arch panel not spider-web; lamps/steps present.
