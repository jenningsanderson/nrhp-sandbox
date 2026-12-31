---
nrhp_ref: '75001167'
name: Crespin, Gregorio, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 132 E. De Vargas St.
gers_id: 0aa6cbbb-f59a-4537-8c66-d8ef5cc0e8d9
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93907898
lat: 35.68387459
eave_height_m: 3.4
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001167
sculpt: sculpt.py
anchor:
  lon: -105.93907898
  lat: 35.68387459
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000006a2fa2ed187c5ac08f4afb308cd741403458271d1b7c5ac0e1e6f9788dd741406391706b1c7c5ac056d4601a86d741405204dd03197c5ac0c81fb18284d74140296e26f0187c5ac04527f0f384d74140c4bfbe8c187c5ac0a30f4c2487d74140227da4d2197c5ac07343f8bc87d7414058ef26ae197c5ac04fdda68988d741408d2d5ff21a7c5ac08a517c2189d74140dbcaa6b71a7c5ac0c5abac6d8ad7414058795d1a1a7c5ac09cd0da238ad741402294ade4197c5ac0a7785c548bd7414082b68b1f197c5ac0b32616f88ad741406a2fa2ed187c5ac08f4afb308cd74140
  bbox:
  - -105.9392346
  - 35.6837314
  - -105.9389984
  - 35.6840049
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

# 75001167 — Crespin, Gregorio, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Early-18th-century adobe Gregorio Crespin House, five rooms+portal in 1867 enlarged to twelve rooms by 1914, flat roof on vigas (carved center viga), brick-color plaster with traced mortar lines (later), fired-brick coping on N/S/W walls, slender rectangular portal posts, rounded adobe fireplaces, smaller similar house on south. Photos: long low one-story adobe, front facing NE, deep portal along front.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `0aa6cbbb-f59a-4537-8c66-d8ef5cc0e8d9` v3, score 48.0, dist 7.9 m,
area 340.3 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Gregorio Crespín House'.
named 'Gregorio Crespín House' score 48 dist 7.9m, 340m2; stepped outline fits enlarged twelve-room adobe + portal. Smaller south house not separately modelled.
Anchor = footprint ring vertex-mean (-105.93907898, 35.68387459), never the NRHP point
(-105.93925120399996, 35.68397075400003).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 73.8°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 3.4 m / total 3.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Portal deepened with slender posts, corbels, beam and oversized carved centre viga; fired-brick coping band projected; rounded adobe fireplace chimneys; south house parapet separated; regular front openings with wood lintels.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Brick-colour plaster via wall baseColorFactor with brick texture, coping line, deep portal with larger regular doors/windows and carved centre viga, flat caps panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 75001167 Crespin, Gregorio, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`75001167-render.png`, 4 azimuths; combined sheet `75001167-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2.5/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: deep front portal and twelve-room flat-roof adobe become one broad pyramidal cap over a near-square block
footprintProblem: merged-south-house

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Portal posts are present on one side, but brick-color plaster, fired-brick coping, carved viga, fireplaces and the smaller south house are missing or merged; openings too few.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: merged-south-house) -->
footprintProblem: merged

## Re-judge (stage 5)
Portal deepened with posts/beam (az180/270) and fireplace chimneys added, but a single broad pyramidal cap over a near-square block persists; brick coping/carved viga not visible, openings tiny.
Re-judge scores: 2.5/2/2.5/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: deep portal improved but twelve-room flat-roof adobe still one pyramidal-capped block
footprintProblem: merged

## Re-judge (stage 6)
Brick-colour walls, coping and deep portal read (az180/270) with flat panelized cap; building remains one huge near-square block, portal covers only part of front, openings sparse/X-sharded. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: twelve-room flat-roof adobe still one oversize merged block
footprintProblem: merged
