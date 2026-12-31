---
nrhp_ref: '74001207'
name: Federal Building
state: new-mexico
county: santa_fe
city: Santa Fe
address: Cathedral Pl. at Palace St.
gers_id: 77191b14-633c-44bb-b63c-f38fb80c7154
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93708601
lat: 35.68705886
eave_height_m: 7.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001207
sculpt: sculpt.py
anchor:
  lon: -105.93708601
  lat: 35.68705886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000030000001f000000d9f1bad9fa7b5ac071a9efa1e9d7414080f4a853f97b5ac0cac6dee6e8d741400377a04ef97b5ac0fa788d02e9d74140c9c04bbaf77b5ac0ad99c640e8d74140b7836cb4f77b5ac059c97d61e8d741400a0f9a5df77b5ac0dd1d6338e8d74140ca8168f7f57b5ac020c6b5ebefd74140e2f7808af47b5ac08d1bc8c4f7d741402f641af2f47b5ac06f021df7f7d7414053c7cfebf47b5ac0da70581af8d74140a08cf161f67b5ac0b0d705cdf8d7414064d0645af67b5ac02d8320f6f8d741401c77ef4df87b5ac0dfcb33e5f9d74140c273a554f87b5ac0df9d21c1f9d741405c3233d8f97b5ac0f1c05b7bfad74140b64c86e3f97b5ac056a0713cfad74140b6a8aa2bfa7b5ac0ec6580b0f8d74140925f9a7df97b5ac05d4f745df8d7414033e197faf97b5ac00be7bfacf5d741408cf84eccfa7b5ac0d0b46911f6d741400ed76a0ffb7b5ac06bad799ff4d74140df24bcf3fa7b5ac01eb40d92f4d74140507e41c1fb7b5ac0bbe69f2af0d7414020fd4003fb7b5ac05c5430cfefd74140c710001cfb7b5ac02c184b47efd74140b0a3bb35fa7b5ac06e4f90d8eed741405c74b2d4fa7b5ac034434f6febd7414085d61e51fc7b5ac0f2672e26ecd74140e451859afc7b5ac04c71b092ead74140f13389d5fa7b5ac0b89d6cb9e9d74140d9f1bad9fa7b5ac071a9efa1e9d74140050000000b6e5adff67b5ac0922bab9fedd7414093c49272f77b5ac04d439e6eead741408cb96b09f97b5ac09a226530ebd741403903c875f87b5ac0df0a7261eed741400b6e5adff67b5ac0922bab9fedd7414005000000d5e4cef1f67b5ac09ab51490f6d74140fa4dbc5ef57b5ac00b15d2d0f5d741402385b2f0f57b5ac001e951a7f2d74140fe1bc583f77b5ac024496b67f3d74140d5e4cef1f67b5ac09ab51490f6d74140
  bbox:
  - -105.9372927
  - 35.6867743
  - -105.9368006
  - 35.6873316
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001207 — Federal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1922 Pueblo Revival federal building/post office, 187ft main facade x 96ft deep, partial basement, ground+second floor, one-story main facade with 9ft covered walkways around two 38ft-square open courts flanking a two-story central wing, one-story projecting side wings, symmetrical plan, main facade east, stucco over brick/concrete frame, wood casements, projecting round vigas, rounded parapets, blunt angles, small towers. Photos: east/north facades with twin tower-like masses, rear postal dock.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `77191b14-633c-44bb-b63c-f38fb80c7154` v3, score 90.0, dist 0.0 m,
area 1389.5 m², sources OpenStreetMap, Overture name 'Museum of Contemporary Native Arts'.
point-in-footprint score 90, Overture name Museum of Contemporary Native Arts (present occupant of the former Federal Building); 1389m2 footprint bbox 56.6x31.5m in frame fits 187x96ft (57x29m) nomination dims. Courtyards are inside the footprint outline, modelled as front walkway/court recesses rather than solid slab.
Anchor = footprint ring vertex-mean (-105.93708601, 35.68705886), never the NRHP point
(-105.93708306199994, 35.687083209000036).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 73.5°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 7.5 m / total 11.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Detached walkway post line removed; twin arched covered-walkway screens before the two courts, parapet bands on all five flat roofs, projecting vigas, regular two-floor casements and arched central entry.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Open courts modelled as perimeter wings around void court floors with inner arcades; flat parapet caps tiled/panelized, larger regular casements, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 74001207 Federal Building (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`74001207-render.png`, 4 azimuths; combined sheet `74001207-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2.5/3/3 = 2.60
Verdict: HELD
Largest discrepancy: flat parapet roofs rendered as broad shallow pyramids and the two open courts/covered walkways collapse into a solid three-block mass with a detached post line
footprintProblem: courtyard-filled

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Twin tower masses and stepped wings are hinted, but the east facade's vigas, rounded parapets, regular casements and court walkways are largely absent; openings are sparse and triangularly distorted.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: courtyard-filled) -->
footprintProblem: merged

## Re-judge (stage 5)
Detached post line gone and walkway screens/vigas/casements added, but 4-azimuth render still shows broad shallow pyramidal roofs, stubby twin towers and no open courts; openings sparse/tiny vs photo east facade.
Re-judge scores: 2.5/2.5/2.5/3/3 = 2.70
Verdict: HELD
Largest discrepancy: flat parapet roofs still read as broad pyramids and the two open courts remain filled solid massing
footprintProblem: merged

## Re-judge (stage 6)
Open court voids with inner arcades and flat panelized parapet caps now read (az90/270), fixing filled courts/pyramids; twin towers remain stubby square blocks vs taller rounded photo towers and casements are sparse/small/X-sharded. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: twin towers stubby and east-facade casement/viga rhythm still sparse
footprintProblem: merged
