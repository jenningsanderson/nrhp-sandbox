---
nrhp_ref: '87000424'
name: Scottish Rite Cathedral
state: new-mexico
county: santa_fe
city: Santa Fe
address: 463 Paseo de Peralta
gers_id: 05c32c15-3e75-471e-8afb-aa2356779e6f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93640968
lat: 35.69166651
eave_height_m: 9.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000424
sculpt: sculpt.py
anchor:
  lon: -105.93640968
  lat: 35.69166651
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000002000000120000006a9ec838eb7b5ac061623dff87d841406a28ffa4eb7b5ac0310cb32b88d841406ba400ace97b5ac0aa09473591d84140699b2cffeb7b5ac0cd21a98592d84140699b2cffeb7b5ac0e449d23593d841409cc7bce9f17b5ac084abf2f395d841407217618af27b5ac0b5dfda8992d841400675dbcff37b5ac0f4cdeca98bd841406b37b00bf57b5ac00f9e640685d841409dd09096ef7b5ac028d2fd9c82d841409d2f5118ef7b5ac034aec96482d84140b515fbcbee7b5ac0a0c0e03f82d841407a17efc7ed7b5ac01781b1be81d841400abe69faec7b5ac0bef3305981d84140575bb1bfec7b5ac065c2d43b81d84140a5f8f884ec7b5ac00b91781e81d84140460a65e1eb7b5ac0875e358584d841406a9ec838eb7b5ac061623dff87d8414005000000036e275bee7b5ac0798a66af88d8414037bd303ef17b5ac06c4c3e2c8ad841400296010cf07b5ac0095a379490d84140690bbe1fed7b5ac06fc9bb348fd84140036e275bee7b5ac0798a66af88d84140
  bbox:
  - -105.9368314
  - 35.6914404
  - -105.9361372
  - 35.6920762
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000424 — Scottish Rite Cathedral

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911-12 Scottish Rite Cathedral, pink stucco reinforced concrete, hipped orange-red clay tile roofs, rectangular plan wrapping open courtyard, Moorish/Alhambra ornament: pointed horseshoe-arched windows/entries, alfiz molding, stylized drains, eaves brackets; entrance tower with two-story horseshoe arch flanked by triple engaged columns, broad stairs; 1950 NE courtyard completion in same materials. Photos: crenellated entrance tower, arched openings, tile hip roofs, pink walls.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `05c32c15-3e75-471e-8afb-aa2356779e6f` v3, score 109.8, dist 0.0 m,
area 2488.8 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Scottish Rite Temple'.
named 'Scottish Rite Temple' score 109.8 point-in 2489m2; footprint outline fills courtyard (fill 0.84), modelled as perimeter wings around court with entrance tower, not solid slab.
Anchor = footprint ring vertex-mean (-105.93640968, 35.69166651), never the NRHP point
(-105.93646778299996, 35.691656056000056).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -15.8°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 9.5 m / total 13.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Entrance tower raised/widened to 16.2m with crenellation on three sides, two-story horseshoe arch in an alfiz frame, triple arched windows above, pink stucco, larger horseshoe windows and eave brackets on the main facade.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Pink stucco via baseColorFactor, entrance tower narrowed/raised with crenellation, horseshoe arch/door/triple columns/alfiz and horseshoe windows at scale on outer and courtyard faces, hip roofs panelized. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 87000424 Scottish Rite Cathedral (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`87000424-render.png`, 4 azimuths; combined sheet `87000424-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2/1.5/1.5/2/3 = 2.00
Verdict: HELD
Largest discrepancy: entrance tower with two-story horseshoe arch and crenellation is essentially missing, leaving a low courtyard ring
footprintProblem: courtyard-filled

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Pink stucco is rendered tan, Moorish horseshoe windows/alfiz/brackets are tiny or absent, and tile roofs are plain slopes; identity is lost despite courtyard plan.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: courtyard-filled) -->
footprintProblem: merged

## Re-judge (stage 5)
Entrance tower raised with crenellation, pink stucco and tile courtyard ring now read in all azimuths, a major fix; but tower is squat/wide vs photo, two-story horseshoe arch tiny at its base and horseshoe windows sparse/small.
Re-judge scores: 3/2/2.5/3.5/3 = 2.80
Verdict: HELD
Largest discrepancy: entrance tower present but squat with underscaled horseshoe arch/openings
footprintProblem: merged

## Re-judge (stage 6)
Pink stucco, crenellated tower, tile courtyard ring and regular horseshoe windows read in all azimuths; tower still squat/wide vs photo and horseshoe arch/alfiz underscaled at its base. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: entrance tower still squat with underscaled horseshoe arch
footprintProblem: merged
