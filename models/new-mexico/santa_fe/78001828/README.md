---
nrhp_ref: '78001828'
name: Second Ward School
state: new-mexico
county: santa_fe
city: Santa Fe
address: 312 Sandoval St.
gers_id: 82a63a15-0d61-4581-82dc-aa6df453bdbb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.94408391
lat: 35.68579008
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001828
sculpt: sculpt.py
anchor:
  lon: -105.94408391
  lat: 35.68579008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000463877056c7c5ac06ffe15e8c9d741400a1a8e426d7c5ac0c8e7ba95cad7414092b5e10b6e7c5ac0710a86cec6d7414039fdeabb6c7c5ac08966f915c6d74140ab590cc36c7c5ac0b3b794f3c5d74140c4622f6f697c5ac0dde05520c4d7414006103e94687c5ac0ab92c83ec8d74140b77d8ffa6b7c5ac07b64181ccad74140463877056c7c5ac06ffe15e8c9d74140
  bbox:
  - -105.9442167
  - 35.6856728
  - -105.943883
  - 35.6858699
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001828 — Second Ward School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1886 Second Ward School, one-story 55x40ft brick, two classrooms; facade sandstone quoins/lintels/head moldings, four front 2/2 double-hung windows flanking central double door with transom, low front platform with railing, hipped standing-seam galvanized roof formerly with flagpole/cupola bell c.1907, corbeled brick chimneys (3 remain of 6), 1910 light-brown pebble-dash stucco, larger north windows. Photos: hip roof, quoins, signs, platform/railing, historic cupola view.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `82a63a15-0d61-4581-82dc-aa6df453bdbb` v4, score 110.0, dist 0.0 m,
area 395.8 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Second Ward School building'.
named score 110 point-in dist 0, 396m2; outline 27.1x14.7m is larger than 55x40ft (16.8x12.2m) school, includes later rear/side additions, modelled as main hip block + rear addition.
Anchor = footprint ring vertex-mean (-105.94408391, 35.68579008), never the NRHP point
(-105.94413439999994, 35.68573574000004).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -18.5°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 4.6 m / total 6.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Merged east addition demoted to low flat-roof volume so the 55x40ft hip-roof school dominates; sandstone quoins, head mouldings, four large front windows flanking central double door with arched transom, cornice band, platform railing rhythm.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Merged east addition shrunk/lowered, hip roof panelized, cupola enlarged, regular tall side windows, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 78001828 Second Ward School (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`78001828-render.png`, 4 azimuths; combined sheet `78001828-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: 55x40ft school is inflated into a much larger two-block hip-roof mass, diluting the four-window/central-door facade
footprintProblem: oversize-merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Hip roof, cupola and chimneys are present, but quoins/head moldings, platform railing rhythm and pebble-dash stucco are weak; several openings are triangular artifacts.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: oversize-merged) -->
footprintProblem: merged

## Re-judge (stage 5)
Hip-roof school now dominates demoted east addition; quoins, platform railing, front windows/central door visible (az180/270) but openings X-distorted and addition still large; cupola tiny.
Re-judge scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: merged east addition still dilutes 55x40ft school facade
footprintProblem: merged

## Re-judge (stage 6)
Hip-roof school with enlarged cupola, quoins and platform railing now dominates shrunken east addition; tall windows are oversize/X-sharded and chimneys overscaled. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3.5/2.5/3.5/3/3 = 3.10
Verdict: HELD
Largest discrepancy: window scale/X-distortion and remaining merged east addition
footprintProblem: merged
