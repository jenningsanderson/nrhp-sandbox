---
nrhp_ref: '87000519'
name: Pflueger General Merchandise Store and Annex Saloon
state: new-mexico
county: santa_fe
city: Lamy
address: NM 41
gers_id: af02c5ce-126b-4c18-8245-a0e06e8499ab
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.88083398
lat: 35.48116331
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000519
sculpt: sculpt.py
anchor:
  lon: -105.88083398
  lat: 35.48116331
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000020000000b6e7436161785ac0d042024697bd414092674de262785ac09c07663b95bd4140c21c983762785ac0f0671dfa93bd414098e5a1a561785ac06d7594de92bd4140c2da183b61785ac0f0afd46993bd4140fe0c6fd660785ac073ea14f593bd4140e19a3bfa5f785ac0ae16331d95bd4140cfd325885f785ac0de86623c94bd4140ffb682015f785ac002bfa14b93bd414094be10725e785ac05ba846f993bd4140005efaf25d785ac0555ba09394bd4140d69931bb5d785ac001b969d894bd4140ca4a38995d785ac0d8dd978e94bd4140355d4f745d785ac043c29c4594bd414030a017ee5c785ac08a6e62ed94bd41405348e81d5d785ac0ba7c355195bd4140a78b5e575d785ac0724001ca95bd41405ff305885d785ac013dca39295bd4140e8493e1b5e785ac0ad3e0dce96bd4140ac1a84b95d785ac03c832b4597bd4140e28c06955d785ac047e92d7997bd414030a017ee5c785ac0b23dc45098bd414011dabcbb5f785ac05c9d52149ebd4140f9dc09f65f785ac032c280ca9dbd4140b1cee79260785ac06865b1039dbd4140b06c8bd761785ac0f8f7be5d9bbd4140e00acd1a61785ac01c78b5dc99bd414093cc45d760785ac02ffd4b5299bd4140282d5c5661785ac0291202a898bd4140f8edda9461785ac0053c1f5498bd4140ab81412d61785ac01260a28b97bd4140b6e7436161785ac0d042024697bd4140
  bbox:
  - -105.8810354
  - 35.4810446
  - -105.880672
  - 35.4813867
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000519 — Pflueger General Merchandise Store and Annex Saloon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Pflueger Store (26x65.5ft) and Annex Saloon (15.7x38.5ft), Lamy, attached one-story sandstone commercial buildings, rectangular, pitched corrugated metal roofs behind false-front facades, symmetrical centered doors, bracketed Italianate cornices; store large display windows (six fixed lights each side) with transoms/kick plates, saloon smaller sash windows and rusticated ashlar alternating courses, 1953 Territorial Revival porch. Photos: false fronts with arched saloon parapet, porch across front, stone side walls.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `af02c5ce-126b-4c18-8245-a0e06e8499ab` v2, score 17.8, dist 22.2 m,
area 674.6 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
ASSUMPTIVE merged: score 17.8 dist 22.2m, 675m2 retail footprint is far larger than documented store+saloon (~214m2) and merges neighbouring Lamy commercial buildings; accepted only as containing footprint, documented pair modelled at its street edge. Provisional identity/footprint.
Anchor = footprint ring vertex-mean (-105.88083398, 35.48116331), never the NRHP point
(-105.88055544899998, 35.480918745000054).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -51.4°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 4.6 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Whole-depth false-front slabs replaced by thin street parapets (store 5.9m, saloon stepped/arched) with bracketed cornices; gable ridges lowered behind them; large display windows with transoms, arched saloon windows, ashlar course bands, heavier porch posts.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Pitched roofs lowered behind thin false fronts and panelized, ashlar striping removed from side walls (saloon front courses only), display windows/transoms/kick plates and porch at scale, stone baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 87000519 Pflueger General Merchandise Store and Annex Saloon (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`87000519-render.png`, 4 azimuths; combined sheet `87000519-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 1.5/2/1.5/2.5/2 = 1.90
Verdict: HELD
Largest discrepancy: false-front sandstone store/saloon pair is buried in overlapping broken roof geometry over an oversize merged footprint
footprintProblem: merged-oversize

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Arched saloon parapet, bracketed cornices, display windows/transoms and rusticated ashlar are not readable; porch canopy floats over distorted openings.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: merged-oversize) -->
footprintProblem: merged

## Re-judge (stage 5)
Thin false-front parapets, bracketed cornices, display windows and porch now read on street facade (az270); but huge grey pyramidal roofs bury the pair, ashlar bands stripe side walls and footprint remains oversize merged.
Re-judge scores: 2.5/2.5/2.5/2.5/2 = 2.40
Verdict: HELD
Largest discrepancy: false fronts improved but oversize merged footprint and pyramidal roofs dominate
footprintProblem: merged

## Re-judge (stage 6)
False fronts, bracketed cornices, display windows/transoms and porch read on street facade (az270), ashlar striping gone; lowered grey pitched roofs still dominate as huge slabs over oversize merged footprint. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: oversize merged footprint and dominating grey roof slabs
footprintProblem: merged
