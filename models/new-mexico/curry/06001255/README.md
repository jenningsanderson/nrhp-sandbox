---
nrhp_ref: '06001255'
name: State Theater
state: new-mexico
county: curry
city: Clovis
address: 504 Main St.
gers_id: 100ae7f7-5f00-4252-ba68-9bdf1d7b8bf7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20577612
lat: 34.40318372
eave_height_m: 9.5
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001255
sculpt: sculpt.py
anchor:
  lon: -103.20577612
  lat: 34.40318372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000000d358b12ecd59c05c89e53b9d3341406b1382b02ecd59c0be2dfdf098334140b020281227cd59c0a6eb2ef59833414045e0fe1227cd59c0444717409d334140e93702a72dcd59c0f148bc3c9d33414000d358b12ecd59c05c89e53b9d334140
  bbox:
  - -103.2059749
  - 34.4031049
  - -103.2055097
  - 34.4032364
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001255 — State Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1940 two-story modernistic theater, barrel roof/stepped parapet, square rear fly tower, blond-brick facade with porcelain-enamel cap, circular glass-block tower above marquee with vertical STATE sign disks, porthole/glass-block windows, triangular marquee, rounded first-floor walls and recessed entry.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 1: GERS `100ae7f7-5f00-4252-ba68-9bdf1d7b8bf7` v1, score 25.0, dist 191.5 m, area 622.1 m², Overture name 'State Theater,', sources OpenStreetMap.

Exact-name reassignment: rejected top candidate Curry County Court House (same GERS as 87000881); chosen State Theater footprint 191.5 m from offset NRHP point.

Anchor = primary footprint ring vertex-mean (-103.20577612, 34.40318372), never the NRHP point
(-103.20607040099998, 34.40514882200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 9.5 m / total 13.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Circular glass-block tower becomes a solid blue cylinder at rear; blond-brick/porcelain facade, portholes, rounded walls and STATE disks absent.

Stage-5 changes: glass-block tower rebuilt in cream over the marquee with blue bands and five STATE disks with letter bars; enlarged portholes with surrounds; rounded facade corners; porcelain-enamel cap and stepped parapet; triangular marquee; blond brick. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: STATE disks enlarged to large blue discs with pale letter bars projecting from the glass-block tower, portholes enlarged with bold surrounds, rounded facade corners thickened, porcelain-enamel cap and stepped parapet projected, and triangular marquee given a pale border and support rods so it reads as marquee, not arrow artifact. Footprint offset remains flagged. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: NRHP point offset; duplicate courthouse candidate rejected. Sign disks/lettering and rounded walls simplified; barrel roof approximated.

## Judge reviews

None yet — awaiting independent judge.
