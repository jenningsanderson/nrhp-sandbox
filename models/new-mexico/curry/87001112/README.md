---
nrhp_ref: '87001112'
name: First Methodist Church of Clovis
state: new-mexico
county: curry
city: Clovis
address: 622 Main St.
gers_id: 65a5c5c0-b001-43c3-a78d-289d32ef1ea6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20577895
lat: 34.40441197
eave_height_m: 9.5
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001112
sculpt: sculpt.py
anchor:
  lon: -103.20577895
  lat: 34.40441197
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000001f6d1a92bcd59c05fcda6c8c6334140a2d68fa82bcd59c04d762277c73341409bc530cc2ecd59c0c4ee3b86c73341405f20add62ecd59c0a9ed7085c1334140ddd49bac2ccd59c0aff25f7bc13341403cf4ddad2ccd59c08bc058dfc03341400949b08229cd59c014483fd0c03341404a0a2c8029cd59c0378eb344c23341404408d9c328cd59c04fd08140c2334140094c4cbc28cd59c011d43abbc633414001f6d1a92bcd59c05fcda6c8c6334140
  bbox:
  - -103.2059838
  - 34.4043217
  - -103.2056113
  - 34.4045265
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001112 — First Methodist Church of Clovis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1924-30 two-story tan-brick Neoclassical church over raised basement, two adjoining flat-roof masses, pedimented portico with four Tuscan columns, dentilated tympanum/entablature, three entry bays with paired doors/transoms, tall nave windows and rear church-school mass with chimneys.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `65a5c5c0-b001-43c3-a78d-289d32ef1ea6` v2, score 90.0, dist 0.0 m, area 679.8 m², sources OpenStreetMap, Microsoft ML Buildings.

Point-in-footprint, score 90; footprint contains nave and school masses.

Anchor = primary footprint ring vertex-mean (-103.20577895, 34.40441197), never the NRHP point
(-103.20581489199998, 34.40437864300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 9.5 m / total 12.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Pedimented portico with four Tuscan columns, dentilated entablature and three entry bays absent; hip roof replaces flat-roof masses.

Stage-5 changes: hip/gable portico roof replaced by entablature slab with stepped pediment and dentil row over four Tuscan columns; three entry bays with paired doors/transoms; nave piers; segmented flat roofs with parapet; tan brick. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Pedimented portico rebuilt as a real temple front: deeper entablature, large stepped pediment with dentil row and tympanum panel, larger Tuscan columns on podium, three entry bays enlarged; nave and church-school masses subdivided by a clear cornice/pier break and tall windows on both sides. Merged footprint remains. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: two masses merged in footprint. Removed stained glass/boarded windows simplified; portico orientation follows Main St. frontage.

## Judge reviews

None yet — awaiting independent judge.
