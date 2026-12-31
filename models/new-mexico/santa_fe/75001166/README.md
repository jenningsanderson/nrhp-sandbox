---
nrhp_ref: '75001166'
name: Bergere, Alfred M., House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 135 Grant Ave.
gers_id: 8488861f-84ec-4339-85ea-7eb97035be19
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93973872
lat: 35.68942883
eave_height_m: 6.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001166
sculpt: sculpt.py
anchor:
  lon: -105.93973872
  lat: 35.68942883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000d2549c6207c5ac06e68ca4e3fd84140c2b68f26287c5ac0cc1cdce742d841404436ebe7287c5ac0cee6ccd13ed8414010296101277c5ac0461d67e43dd841404c44ae8a267c5ac074dd4a6540d841407ce82741247c5ac033ac3d473fd84140ffaf3a72247c5ac07b30293e3ed8414019e76f42217c5ac052b7b3af3cd841400d2549c6207c5ac06e68ca4e3fd84140
  bbox:
  - -105.9399967
  - 35.689352
  - -105.9395004
  - 35.6895418
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001166 — Bergere, Alfred M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Early-1870s Fort Marcy officers' quarters Plan C at 135 Grant Ave, one of two survivors; originally L-shaped cross-gabled tin roof, 3 brick chimneys, full front porch on 8 squared beams with railing, L rear porch, 18 double-hung windows with dark green shutters, paneled/glazed front door. 1926: cross-gable removed, upper story squared, flat roof Spanish-Pueblo conversion, 5 second-floor bedrooms, new front porch and large-pane first-floor windows, south sunroom, east utility/bath additions and garage. Photos: two-story flat-roof front facing west with two-level porch/balcony, rear pitched kitchen wing and chimneys.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `8488861f-84ec-4339-85ea-7eb97035be19` v2, score 27.6, dist 12.4 m,
area 409.4 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
ASSUMPTIVE nearest: score 27.6, dist 12.4m, 409m2, no name; accepted because it is the large two-story house form east of Grant Ave opposite the named Tully House, L/stepped outline (42.5x14.4m incl. east additions/garage) fits main block + east wing. Provisional identity.
Anchor = footprint ring vertex-mean (-105.93973872, 35.68942883), never the NRHP point
(-105.93997659099995, 35.68928453400002).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -16.6°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 6.8 m / total 7.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Two-level west porch rebuilt with paired posts/corbels, deck slabs and railings both levels; south sunroom with large panes; parapet bands assert flat-roof front; east gable ridge lowered 5.0->4.3; larger shutter-dark windows.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Two-story flat-roof front raised parapet with shuttered regular bays; middle/east additions lowered and demoted, brick chimneys, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 75001166 Bergere, Alfred M., House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`75001166-render.png`, 4 azimuths; combined sheet `75001166-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/2.5/2.5 = 2.30
Verdict: HELD
Largest discrepancy: two-story flat-roof front with two-level porch/balcony reads as three descending pitched-roof blocks stretching east
footprintProblem: merged-additions

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
The 1926 Spanish-Pueblo conversion, squared upper story, sunroom and shuttered/large-pane rhythm are not legible; porch is a thin slab and openings are sparse.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: merged-additions) -->
footprintProblem: merged

## Re-judge (stage 5)
Two-level west porch with posts/rails and south sunroom now visible (az180/270), but model remains three descending pitched/pyramidal blocks eastward; flat-roof Spanish-Pueblo front and shuttered rhythm not legible.
Re-judge scores: 2.5/2/2.5/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: two-story flat-roof front still reads as descending pitched-roof blocks
footprintProblem: merged

## Re-judge (stage 6)
Two-story flat-roof front and two-level porch now read (az180/270) with shutter-dark bays; long descending middle/east additions still dominate and front fenestration is obscured/X-sharded. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged east additions/garage still outweigh the Spanish-Pueblo front
footprintProblem: merged
