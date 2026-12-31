---
nrhp_ref: '84000431'
name: Allison Dormitory
state: new-mexico
county: santa_fe
city: Santa Fe
address: 433 Paseo de Peralta
gers_id: 7aa40c50-e9d7-4c30-afea-6fef2c03cf07
overture_version: 2
status: finished
held_reason: null
lon: -105.93679297
lat: 35.69291309
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000431
sculpt: sculpt.py
anchor:
  lon: -105.93679297
  lat: 35.69291309
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000ccc12275f17b5ac0438f183db7d8414088da9145f57b5ac05a27d30db9d84140ca6a5fe5f57b5ac07319eda7b5d84140ff69b466f57b5ac02cf75d6cb5d841406a036674f67b5ac0f4dce79dafd84140462ae7e6f67b5ac09402c1d2afd84140bd5a4986f77b5ac0f5166aa8acd84140e797778bf67b5ac06cd73a27acd8414036559c0ff47b5ac01a3b3cdfaad8414024bc98c1f37b5ac0324ff8b6aad84140c5cd041ef37b5ac0d76d50fbadd8414066660badf37b5ac0c58c953daed84140f5b06197f27b5ac0df5f4e1ab4d8414031ccae20f27b5ac0037ee8ddb3d84140ccc12275f17b5ac0438f183db7d84140
  bbox:
  - -105.9369827
  - 35.6927098
  - -105.9366124
  - 35.6931474
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000431 — Allison Dormitory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1929 Allison-James Dormitory/Dining Hall, two-story clay-tile Mission style, I-shaped plan long dimension N-S, gray-brown stucco, hipped Spanish-tile roof 5:10 pitch with 2ft overhang on exposed rafters, 4 west + 2 east hipped dormers, 3 stuccoed chimneys with cast-stone caps, 6/6 double-hung windows many double-ganged, principal west entrance double doors + fanlight, cast-stone lancet-arch surround/engaged columns, shaped gable above entrance with round attic window, concrete foundation. Photos: I-plan wings, dormers, arched entry.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `7aa40c50-e9d7-4c30-afea-6fef2c03cf07` v2, score 62.4, dist 2.6 m,
area 856.9 m², sources OpenStreetMap, Overture name 'Allison Dormitory'.
exact-name score 62.4 dist 2.6m 857m2; outline 22.2x44.1m I-shape modelled as central spine + end wings.
Anchor = footprint ring vertex-mean (-105.93679297, 35.69291309), never the NRHP point
(-105.93692458199996, 35.69291474000005).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -16.2°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Floating slab replaced by full-height entrance bay with stepped shaped gable and oculus, large lancet-arch surround, double door with fanlight, engaged columns, steps, exposed-rafter brackets both eaves.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Entrance bay widened with shaped gable, lancet arch/door/fanlight/columns/steps at scale; regular double-ganged windows on spine, wings and end walls; hip roofs panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 84000431 Allison Dormitory (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84000431-render.png`, 4 azimuths; combined sheet `84000431-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 3.5/3/2.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: principal west entrance's shaped gable, lancet-arch cast-stone surround and fanlight are reduced to a floating slab and tiny door
footprintProblem: none-significant

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
I-plan, tile hip roofs, dormers, chimneys and regular 6/6 openings are the strongest in this batch, but entrance identity and exposed rafters/engaged columns fail the detail pass.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: none-significant) -->
footprintProblem: none

## Re-judge (stage 5)
Entrance bay with stepped shaped gable, lancet surround, fanlight, columns and steps replaces floating slab (az180/270); I-plan tile hips/dormers/chimneys strong, but entrance still small vs photo and 6/6 window rhythm sparse with blank end walls.
Re-judge scores: 3.5/2.5/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: principal entrance improved but underscaled and regular fenestration too sparse
footprintProblem: none

## Re-judge (stage 6)
I-plan tile hips, dormers, chimneys and widened shaped-gable entrance with lancet arch/fanlight/columns/steps read (az180/270); double-ganged windows now cover spine/wings/ends though overlapping X-shards persist. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: overlapping window geometry X-shards the regular fenestration
footprintProblem: none
