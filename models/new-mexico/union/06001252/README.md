---
nrhp_ref: '06001252'
name: Luna Theater
state: new-mexico
county: union
city: Clayton
address: 2-6 Main St.
gers_id: e3f9b264-1dc9-4c5d-827c-2de23686bde2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.18497443999999
lat: 36.45111548
eave_height_m: 8.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001252
sculpt: sculpt.py
anchor:
  lon: -103.18497443999999
  lat: 36.45111548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d4afbecbd6cb59c04eb0a481c43942409c8df051dacb59c0f00f00c1c13942409e0c8e92d7cb59c019dc20a4b83942400bcff00bd4cb59c0767cc564bb39424099e5fc5ed4cb59c094331477bc394240d4afbecbd6cb59c04eb0a481c4394240
  bbox:
  - -103.1852002
  - 36.4509473
  - -103.1848173
  - 36.4513094
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001252 — Luna Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Mission Revival pebble-dash stucco theater, two-story auditorium with adjacent one-story store, unified facade/parapets, recessed entry with arched transom and ticket booth, triangular marquee, vertical LUNA sign, commercial windows/doors flanking entry, flat/asphalt roof behind parapet.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `e3f9b264-1dc9-4c5d-827c-2de23686bde2` v1, score 22.9, dist 188.6 m, area 754.8 m², Overture name 'Luna Theatre', sources OpenStreetMap.

Exact-name reassignment: chosen Luna Theatre footprint; rejected nearer unnamed 826.6 m2 candidate. NRHP point is offset 188.6 m.

Anchor = primary footprint ring vertex-mean (-103.18497443999999, 36.45111548), never the NRHP point
(-103.18580516099996, 36.45301334100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -64° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 8.8 m / total 10.8 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Mission Revival stepped parapets, recessed arched entry/ticket booth, triangular marquee and vertical LUNA sign absent; corrugated sloped roof dominates.

Stage-5 changes: corrugated barrel steps replaced by flat roof behind Mission stepped parapets; recessed arched entry with ticket booth; triangular marquee prism; enlarged vertical LUNA sign with four letter panels and moon disc; flanking commercial windows. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Vertical LUNA sign doubled in width/depth with four large pale letter panels, Mission stepped parapets raised and capped in trim, moon disc moved clear of the sign and enlarged, poster cases added flanking the recessed entry, and auditorium/store long sides and rear given regular windows and pilasters instead of blank slabs. Adjacent store remains merged in footprint; theatre portion is the legible stepped-parapet block. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: NRHP point offset; adjacent store included in footprint. Sign lettering/lunar face simplified; barrel roof approximated.

## Judge reviews

None yet — awaiting independent judge.
