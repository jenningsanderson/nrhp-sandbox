---
nrhp_ref: '78001827'
name: Digneo-Valdes House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1231 Paseo de Peralta
gers_id: 329413e1-a6c2-45ee-8aac-996b3983b8cb
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93973289
lat: 35.68132993
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001827
sculpt: sculpt.py
anchor:
  lon: -105.93973289
  lat: 35.68132993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000082a8fb00247c5ac07e1af7e637d74140c394ede8247c5ac00d03f11538d741406aa8ac01257c5ac06163a8d436d7414017067646257c5ac0431cebe236d74140abf35e6b257c5ac032891f0835d74140e753c72a257c5ac07a4f8afb34d74140edcbe37a257c5ac0c912e7f230d74140f4bf01d2237c5ac0523ea99b30d74140b862354c237c5ac07e62ae5637d7414053245f09247c5ac0d28e1b7e37d7414082a8fb00247c5ac07e1af7e637d74140
  bbox:
  - -105.9397876
  - 35.6811709
  - -105.9396544
  - 35.6813991
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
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

# 78001827 — Digneo-Valdes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1889 Digneo-Valdes House, 1.5-story hand-moulded brick on sandstone foundation, cross-gabled red composition roof, corbeled brick chimneys, large bay window, Eastlake porch, semi-circular louvered windows under eaves, colored-glass corner panes, sandstone lintels, south additions c.1900 and c.1920, basement office addition. Photos: front gable with bay, ornate porch columns/arches, side gable with semicircular vent, brick side elevation.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `329413e1-a6c2-45ee-8aac-996b3983b8cb` v3, score 43.6, dist 21.4 m,
area 231.9 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Digneo-Valdes House'.
REASSIGNED to exact-name 'Digneo-Valdes House' candidate (score 43.6 dist 21.4m 232m2); nearer top candidate is the distinct 'Digneo-Moore House' (154m2) rejected despite NRHP point proximity. Long outline includes south additions.
Anchor = footprint ring vertex-mean (-105.93973289, 35.68132993), never the NRHP point
(-105.93999403199996, 35.68135030900004).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 82.8°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 3.8 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Front bay rebuilt as projecting cross-gabled bay with large/coloured-glass-scale windows and semicircular vent; Eastlake porch enlarged with turned-scale columns, corbel blocks, brackets and porch arches; sandstone lintels; deeper brick/darker roof.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Brick via baseColorFactor, front cross-gable raised with semicircular vents, floating chimney slab replaced by seated corbelled chimney, additions demoted, regular openings. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 78001827 Digneo-Valdes House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`78001827-render.png`, 4 azimuths; combined sheet `78001827-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/2.5/3 = 2.40
Verdict: HELD
Largest discrepancy: cross-gabled brick house with front bay and Eastlake porch reads as two long red gable bars with a flat canopy
footprintProblem: reassigned-exact-name

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Sandstone lintels, semicircular louvered vents, corbeled chimneys, colored-glass bay and ornate porch arches/columns are absent; brick material is generic tan.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: reassigned-exact-name) -->
footprintProblem: merged

## Re-judge (stage 5)
Eastlake porch arches/columns and front bay added (az90/180), but cross-gable identity weak, walls render tan not brick, openings sparse/triangular, floating chimney slab on roof.
Re-judge scores: 2.5/2/2.5/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: cross-gabled brick house still reads as long tan gable bars
footprintProblem: merged

## Re-judge (stage 6)
Brick colour, Eastlake porch arches and seated chimney fixed; cross-gable remains weak against long gable-bar additions, semicircular vent tiny, openings sparse/X-sharded. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 2.5/2.5/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: cross-gabled identity still lost in long merged gable bars
footprintProblem: merged
