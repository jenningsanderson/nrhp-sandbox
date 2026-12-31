---
nrhp_ref: '88001563'
name: Superintendent's Residence
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1060 Cerrillos Rd., NMSD
gers_id: 96258210-c22c-49cf-ab69-8a42ff24bb6a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.95531809
lat: 35.67720597
eave_height_m: 6.6
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001563
sculpt: sculpt.py
anchor:
  lon: -105.95531809
  lat: 35.67720597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000083520f2c227d5ac0a6811fd5b0d64140871ae0dd257d5ac09fecc1ffb1d64140f2fb485b267d5ac04eb857e6add641403bb1e2af247d5ac01e7c725eadd64140298b0cbc247d5ac0ef6d9ffaacd64140a04bdd3a247d5ac072c284d1acd641403b10a331247d5ac05adcda1dadd641404232d3ac227d5ac0789961a3acd64140660b523a227d5ac0173d015eb0d6414083520f2c227d5ac0a6811fd5b0d64140
  bbox:
  - -105.9554661
  - 35.6771435
  - -105.9552107
  - 35.6773071
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001563 — Superintendent's Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1906 Superintendent's Residence, NMSD, two-story masonry/stucco Spanish-Pueblo Revival, flat roof rounded parapets, recessed metal casements with exposed wood lintels, main entrance porch round wood columns/corbels, small wood balcony SE side, vigas through walls between stories, rear addition, original L-shaped. Photo: south facade, portal, balcony, stepped parapet.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `96258210-c22c-49cf-ab69-8a42ff24bb6a` v2, score 58.0, dist 7.0 m,
area 305.8 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name "Superintendent's Residence".
exact-name score 58 dist 7.0m 306m2; near-rectangular outline 20.8x15.4m fits residence+addition.
Anchor = footprint ring vertex-mean (-105.95531809, 35.67720597), never the NRHP point
(-105.95530341999995, 35.67708238300003).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -10.9°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 6.6 m / total 7.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Stepped parapet bands distinguishing L-plan masses; south portal with round columns/corbels/beam; SE balcony deck with railings two sides; regular recessed casements with wood lintels; through-viga row between stories.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Massing rebuilt as L-plan with open court notch, stepped parapets per wing, south portal/balcony retained, regular casements on all elevations, flat caps panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 88001563 Superintendent's Residence (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`88001563-render.png`, 4 azimuths; combined sheet `88001563-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/3/3 = 2.50
Verdict: HELD
Largest discrepancy: two-story L-shaped residence with south portal and SE balcony becomes a single broad pyramidal-cap block
footprintProblem: rear-addition-merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Portal/balcony are thin slabs, recessed casements and wood lintels are sparse/distorted, and stepped rounded parapets are absent.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: rear-addition-merged) -->
footprintProblem: merged

## Re-judge (stage 5)
South portal, SE balcony with railings and casements added (az0/270); but L-plan still a single broad pyramidal-cap block, stepped rounded parapets absent and side elevations blank.
Re-judge scores: 2.5/2.5/2.5/3/3 = 2.70
Verdict: HELD
Largest discrepancy: two-story L-shaped residence still one pyramidal-cap block
footprintProblem: merged

## Re-judge (stage 6)
L-plan court notch, stepped parapets, south portal/balcony and casements now read; detached floating panels/viga fragments (az0/180/270) and huge X-sharded openings mar all elevations. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: floating detached fragments and X-sharded openings
footprintProblem: merged
