---
nrhp_ref: '84003054'
name: Alarid, Ricardo, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 534 Alarid St.
gers_id: 2865f645-4ae7-4315-9474-607f1a055825
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.95275756
lat: 35.68244003
eave_height_m: 3.4
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003054
sculpt: sculpt.py
anchor:
  lon: -105.95275756
  lat: 35.68244003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000008c40063cfa7c5ac03607639f5bd74140cd018239fa7c5ac0c537143e5bd74140562aa8a8fa7c5ac08a7b87365bd7414074886eacfa7c5ac018eeb7d15bd7414062348694fa7c5ac0426d65d35bd74140500eb0a0fa7c5ac0e8bf07af5dd7414067052bf3fb7c5ac0358b61985dd74140854ce8e4fb7c5ac0a2eb67565bd741402c0483b5fb7c5ac0f5e9c2595bd74140bb90589cfb7c5ac06222ef6657d74140e5e48fb3fa7c5ac06e5adf7657d7414021037976f97c5ac0f70fd88b57d7414039454772f97c5ac0159f4ced56d74140e0a0bdfaf87c5ac0515bd9f456d741407b6583f1f87c5ac016d3968455d74140760aa826f77c5ac004c4c9a255d74140fed6a94df77c5ac0ad7f7cae5bd741403fd7080ef97c5ac0bf8e49905bd7414015585b0cf97c5ac0b92d36525bd741408c5aab87f97c5ac0e9b1d2495bd741404b992f8af97c5ac05a8121ab5bd741408c40063cfa7c5ac03607639f5bd74140
  bbox:
  - -105.9528778
  - 35.6822973
  - -105.9525849
  - 35.6825465
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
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

# 84003054 — Alarid, Ricardo, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1902-11 Ricardo Alarid House, one-story ell-shaped adobe with cement plaster painted white, simple portal along entire main facade, flat roof front section, slightly pitched rear addition, large for neighbourhood, set back on large lot, dark pine wainscot/woodwork. Photos: long portal with posts, white walls, rear addition, deteriorated but little altered.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `2865f645-4ae7-4315-9474-607f1a055825` v2, score 30.5, dist 9.5 m,
area 463.4 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
ASSUMPTIVE nearest score 30.5 dist 9.5m 463m2 unnamed; ell/stepped outline (27.9x25.4m) fits large ell adobe + portal, neighbours are small houses 22m+ away. Provisional.
Anchor = footprint ring vertex-mean (-105.95275756, 35.68244003), never the NRHP point
(-105.95249337599995, 35.68237902200008).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -87.6°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 3.4 m / total 3.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Brown caps removed: white cement-plaster walls/roof, rear pitch lowered; full-facade portal with heavy dark posts, corbels, beam and roof slab; flat front parapet band; larger dark-wood openings.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

White cement plaster via baseColorFactor, flat front parapet/roof panelized, rear pitched addition lowered, portal posts and regular openings with dark lintels/wainscot. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 84003054 Alarid, Ricardo, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84003054-render.png`, 4 azimuths; combined sheet `84003054-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2.5/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: white cement-plaster ell with full-facade portal becomes two brown pyramidal-roof blocks and a thin post canopy
footprintProblem: assumptive-merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Portal posts are present, but white walls, flat front roof, slightly pitched rear addition and dark woodwork are contradicted by brown caps and sparse openings.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: assumptive-merged) -->
footprintProblem: merged

## Re-judge (stage 5)
White cement-plaster walls/roof and full-facade heavy-post portal now read (az180/270), fixing colour/portal; but both ell blocks still carry pyramidal caps instead of flat front roof and openings are sparse.
Re-judge scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: flat front roof still a pyramidal cap over white ell
footprintProblem: merged

## Re-judge (stage 6)
White cement plaster, flat front parapet and full heavy-post portal now read (az180/270); rear pitched merged addition remains large and openings sparse/X-sharded. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: merged rear addition still rivals the flat-roof front ell
footprintProblem: merged
