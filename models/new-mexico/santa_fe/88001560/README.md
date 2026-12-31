---
nrhp_ref: '88001560'
name: School Building Number 2
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1060 Cerrillos Rd., NMSD
gers_id: c3645cd9-c09e-457f-908a-586e4cfbb422
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.95734656
lat: 35.67649526
eave_height_m: 7.2
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001560
sculpt: sculpt.py
anchor:
  lon: -105.95734656
  lat: 35.67649526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007997e6b1417d5ac03698e19a96d641407fc74b92427d5ac0cbe7267b95d64140126745d4447d5ac0c9d57e219ad64140071be8eb437d5ac02e814a4b9bd6414013f7b3b3437d5ac0991d98929bd641402370da42467d5ac0787c7bd7a0d64140cf09eb10497d5ac0b087403f9dd64140d52b1b8c477d5ac00a97fa1e9ad641404069a851487d5ac0b856201f99d641405ec4d21b497d5ac0d0566f1e98d64140ac4dad08487d5ac0603134e895d64140f9d687f5467d5ac08f81864897d641403097f9b3447d5ac0bb12dca392d641404d6551d8457d5ac0d98de32c91d641401941bedf437d5ac01714611e8dd6414074f7efb03f7d5ac03e67c17a92d641407997e6b1417d5ac03698e19a96d64140
  bbox:
  - -105.9575872
  - 35.6761816
  - -105.9570124
  - 35.6767835
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001560 — School Building Number 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 School Building Number 2, NMSD, two-story masonry/stucco Spanish Pueblo Revival, symmetrical stepped massing, flat roof rounded parapets, 6/6 double-hung windows with exposed wood lintels, entry portal with projecting vigas/round columns/corbel beams, paired doors with sidelites+transom, French doors above entry, 1955 rear addition, original somewhat I-shaped. Photo: south facade stepped masses, portal, vigas, tall entry bay.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `c3645cd9-c09e-457f-908a-586e4cfbb422` v3, score 90.0, dist 0.0 m,
area 1402.1 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Dillon Hall'.
point-in score 90, Overture name 'Dillon Hall' (present name), 1402m2 two-story school form fits; Connor Hall (3-story, named) is separate candidate. Identity by point-in + two-story stepped form, renamed.
Anchor = footprint ring vertex-mean (-105.95734656, 35.67649526), never the NRHP point
(-105.95722890299999, 35.67639088200008).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 38.1°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 7.2 m / total 7.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Stepped parapet bands on all three masses; entry portal rebuilt with round columns, corbels, beam and roof; projecting viga row; symmetrical 6/6-scale windows with wood lintels, paired doors with sidelites, French doors above entry.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Stepped symmetrical facade, entry portal, vigas, paired/French doors rebuilt on exterior south wall plane (stage-5 facade was at internal seam); regular windows all elevations, flat caps panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 88001560 School Building Number 2 (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`88001560-render.png`, 4 azimuths; combined sheet `88001560-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2/1.5/1.5/3/3 = 2.20
Verdict: HELD
Largest discrepancy: symmetrical stepped two-story south facade with entry portal/vigas is absent; model is three blank flat blocks
footprintProblem: rear-addition-merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Rounded parapets, 6/6 windows with wood lintels, paired doors/sidelites and French doors above entry are not expressed; openings are a handful of dark slots.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: rear-addition-merged) -->
footprintProblem: merged

## Re-judge (stage 5)
Stage-5 south facade/portal/windows are placed at the internal seam between masses and are essentially invisible in all four azimuths; model remains three blank flat/pyramidal blocks with a few end windows, stepped symmetrical facade absent.
Re-judge scores: 2/1.5/2/3/2.5 = 2.20
Verdict: HELD
Largest discrepancy: symmetrical stepped south facade with entry portal is buried/invisible
footprintProblem: merged

## Re-judge (stage 6)
Stepped facade, entry portal and regular windows now on exterior south wall (az0) with rhythm on other elevations; central stepped tower/symmetry of photo absent and three long low merged blocks dominate. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 2.5/3/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: photo's stepped symmetrical central massing still absent
footprintProblem: merged
