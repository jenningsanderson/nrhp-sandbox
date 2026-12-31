---
nrhp_ref: '80002570'
name: San Ysidro Church
state: new-mexico
county: sandoval
city: Corrales
address: Church Rd.
gers_id: 41301925-b785-4630-8bc3-03b0e37cc351
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.61563438333333
lat: 35.23367034166667
eave_height_m: 5.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002570
sculpt: sculpt.py
anchor:
  lon: -106.61563438333333
  lat: 35.23367034166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000fc87992265a75ac00c40a374e99d414026ab22dc64a75ac0d582cdefea9d41406030c91267a75ac09936d208ec9d4140bfab2f5c67a75ac02ffce07cea9d414071dd393968a75ac05805c5eaea9d4140f4e967a068a75ac0779a71bfe89d4140fbdae9bd67a75ac08f52094fe89d4140a738b30268a75ac02b4b19dde69d4140a8c821e266a75ac0c052a74de69d4140d707a3a366a75ac0e36a099ee79d414020d7e14364a75ac096010c70e69d4140388f79d363a75ac0ee128bcee89d4140fc87992265a75ac00c40a374e99d4140
  bbox:
  - -106.6157609
  - 35.2335908
  - -106.6154679
  - 35.2337657
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002570 — San Ysidro Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Post-1868 one-story adobe cruciform church, corner front towers with wooden cupolas and steep pyramid corrugated-metal roofs and crosses, main gable roof, transept hip roofs, sacristy shed roof, polygonal apse, center double doors, square window above, long narrow 2/2 windows, buttressed front towers.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `41301925-b785-4630-8bc3-03b0e37cc351` v2, score 26.0, dist 14.0 m, area 310.9 m², sources OpenStreetMap, Microsoft ML Buildings.

Nearest historic cruciform footprint, 14.0 m. Rejected named San Ysidro Catholic Church candidate 296.4 m away: nomination distinguishes historic west church from 1966 east highway church.

Anchor = primary footprint ring vertex-mean (-106.61563438333333, 35.23367034166667), never the NRHP point
(-106.61534604699995, 35.233593333000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -17° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 5.5 m / total 11.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Corner towers/cupolas are oversized versus photos; polygonal apse is a rectangular box and long narrow windows are sparse.

Stage-5 changes: corner towers/cupolas reduced in plan and height; polygonal apse prism with hexagonal cap replacing rectangular box; five long narrow windows each nave side, transept windows, tower belfry arches and cornices. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Corner cupolas rebuilt larger with octagonal drums, arched openings, cornices and steeper caps with crosses; front given paired doors with bold surround, large square window above with grid, and stepped gable parapet between towers; nave windows given pale surrounds. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: cruciform/apse footprint simplified. Polygonal apse approximated as rectangular mass.

## Judge reviews

None yet — awaiting independent judge.
