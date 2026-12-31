---
nrhp_ref: 83001129
name: Brewster Memorial Hall
state: new-hampshire
county: carroll
city: Wolfeboro
address: S. Main and Union Sts.
gers_id: 099547f2-452e-49c7-bfdd-bd9a0148145b
overture_version: 2
status: finished
held_reason: null
lon: -71.21018898333334
lat: 43.58479526666667
eave_height_m: 9.0
total_height_m: 30.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001129
sculpt: sculpt.py
anchor:
  lon: -71.21018898333334
  lat: 43.58479526666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006fd40ad377cd51c0125cf635dcca45408156050f78cd51c057bf886cd6ca45405e58480a76cd51c01bd5e940d6ca45409afdcbff75cd51c0c1131f44d7ca454061c614ac71cd51c00f8354e5d6ca4540964fa09971cd51c0976027abd8ca4540d7b15b1572cd51c0261b0fb6d8ca4540d88349f171cd51c0d79f692edcca4540d8f9128571cd51c072642f25dcca4540f612be5271cd51c09f32480be1ca454042791f4773cd51c0455d1036e1ca4540a1dd7c7e73cd51c0f58a02d8dbca45406fd40ad377cd51c0125cf635dcca4540
  bbox:
  - -71.2104528
  - 43.5846635
  - -71.2100417
  - 43.5849979
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: ae25bf2c-0de0-415d-93f9-b3c1233f7b59
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001129 — Brewster Memorial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF page 1 viewed)

Romanesque Revival brick (common bond Flemish variation, red cement), slate roofs, copper ridge/finials; two-story hip-roofed main block, 101 ft SW clock tower square plan projecting south/west with pyramidal roof, shorter three-story SE tower pyramidal, 1.5-story gable rear wing offset east with two cross gables; south facade five storefronts with plate glass/transoms, five large 12/2 arched second-story windows with 8-pane tympanums and brick hoodmoulds, central brick gable dormer; tower entry compound semicircular arch, granite steps, balconied arched window, clock faces in recessed arched panels with louvers/columns, sawtooth brick courses. Photo 1 viewed from SW: clock tower left, hip roof, east tower, wing gable right with tall chimney.

## Match decision

confident reassignment: REJECTED top 7b74707d (2065m2, class school, merged school block, point-in) for candidate 099547f2 named Wolfeboro Town Hall, 685m2, 15.8m, main-block+NE-wing shape matching Section 7. Chosen GERS `099547f2-452e-49c7-bfdd-bd9a0148145b` v2, score 24.2,
dist 15.8 m, area 685 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.21018898333334, 43.58479526666667), never the NRHP point [-71.20984856499996, 43.58494896700006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -3.4°),
   roof/tower massing per nomination (see sculpt.py comments for dimensions).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.0 m / total 30.8 m from nomination form,
stated dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

5. Fix round (stage-5, judge HELD 3.40): 3 m clock discs replaced by recessed arched clock panels (trim arch panel + 1.35 m dial + louver slats below) on south/west/east tower faces. SE tower rebuilt as a square tower at the south end with a square pyramidal roof and finial; the east range behind it is now a lower hip-roofed annex at main eave height (was a 17.7 m block under an elongated pyramid). Regression/detail: five storefronts / five arched second-story windows and tower window rhythm unchanged and regular; annex east windows re-aligned to the two masses.

## Judge reviews

# Judge review — 83001129 Brewster Memorial Hall
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Shrink 3m clock discs to recessed arched clock panels; fix SE tower pyramid proportions
footprintProblem: none
Brick Romanesque block, 101ft SW tower, five storefronts and arched second-story windows match photo.
Clock faces are oversized discs; SE tower roof is an elongated pyramid over a tall plain shaft.
Rear wing/cross gables and balcony present; reassignment away from merged school block is justified.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Rear wing cross-gables and balcony still simplified vs photo
footprintProblem: none
Oversized clock discs replaced by recessed arched clock panels with dial and louvers; SE tower rebuilt square with pyramidal roof and east range lowered to a hip annex.
Five storefronts and five arched second-story windows unchanged and regular. Improvement +0.40 over prior 3.40.
