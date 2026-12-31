---
nrhp_ref: '99001680'
name: Lujan--Ortiz House
state: new-mexico
county: santa_fe
city: Jaconita
address: 1 mi. from NM 502 on Co. Rd. 84
gers_id: 0150eed8-d5ec-42aa-9281-4be1e9f1a6b6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.05911018
lat: 35.88639318
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001680
sculpt: sculpt.py
anchor:
  lon: -106.05911018
  lat: 35.88639318
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ab5e7ea7c9835ac054feb5bc72f141407651f4c0c7835ac07d91d09673f1414064e60297c7835ac0e38a8ba372f14140651a4d2ec6835ac05abbed4273f141402fa52e19c7835ac00491459a78f14140583849f3c7835ac0103fff3d78f1414029b4acfbc7835ac022aaf06778f14140341477bcc9835ac0990e9d9e77f1414028806264c9835ac05396218e75f141403fa88b14ca835ac0003ca24275f14140ab5e7ea7c9835ac054feb5bc72f14140
  bbox:
  - -106.059209
  - 35.886311
  - -106.058971
  - 35.886493
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001680 — Lujan--Ortiz House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Lujan-Ortiz House, Jaconita, Northern NM vernacular adobe, four rooms in north-south row, walls 22-24in thick slightly over 11ft tall, adobe gable ends, pitched metal roof, each room exterior door on east under full-length dropped portal with turned posts, pedimented window lintels, mud plaster, pole barn parallel 65ft away (not modelled). Photos: long gabled adobe, east portal, small windows, barn separate.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `0150eed8-d5ec-42aa-9281-4be1e9f1a6b6` v2, score 90.0, dist 0.0 m,
area 304.5 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
point-in score 90 dist 0, 305m2; outline 19.4x18.9m includes portal/additions, main four-room row modelled with east portal. Barn is separate footprint, excluded.
Anchor = footprint ring vertex-mean (-106.05911018, 35.88639318), never the NRHP point
(-106.05907046799996, 35.88637264000005).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -74.3°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 3.5 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Roof reoriented: ridge along the north-south row with adobe gable ends (was hip-like across), ridge lowered 6.4->5.7, chimneys seated on ridge (were floating), four room doors with pedimented lintels, dropped east portal with turned-scale posts/corbels/beam.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Main mass narrowed to four-room N-S row with west addition demoted, four room doors with pedimented lintels on east wall under full-length dropped portal, gable roof panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 99001680 Lujan--Ortiz House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`99001680-render.png`, 4 azimuths; combined sheet `99001680-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2.5/3/3 = 2.60
Verdict: HELD
Largest discrepancy: four-room north-south row with adobe gable ends becomes a near-square pyramidal hip mass
footprintProblem: portal-included

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
East dropped portal on posts is present, but each room's exterior door, pedimented lintels, mud plaster and pitched metal roof over a long row are not legible; a chimney floats in one azimuth.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: portal-included) -->
footprintProblem: merged

## Re-judge (stage 5)
Ridge reoriented along north-south row with adobe gable ends, chimneys seated and dropped east portal with posts added; but plan still near-square/wide, four room doors not visible under portal and openings sparse.
Re-judge scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: four-room row still near-square with room doors illegible
footprintProblem: merged

## Re-judge (stage 6)
N-S gable row with adobe ends, seated chimneys and full-length dropped east portal read; west flat addition still equals main row in length and four room doors remain barely visible under portal. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: four room doors illegible and west addition undemoted in plan
footprintProblem: merged
