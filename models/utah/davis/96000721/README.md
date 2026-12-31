---
nrhp_ref: 96000721
name: Stewart, LeConte, House
state: utah
county: davis
city: Kaysville
address: 172 W. 100 South
gers_id: 0c855572-e899-44e5-9017-b6df21ac0655
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.94170829
lat: 41.03401961
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000721.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000721.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000721
anchor:
  lon: -111.94170829
  lat: 41.03401961
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d706dd1445fc5bc03d5409055b8444403c2b0e0c45fc5bc07dadf0d35d844440e899a8ef46fc5bc05f6633e25d8444404dd5e2f846fc5bc0b49e10f05a84444018dcc5ea45fc5bc078e283e85a8444400cbbdeec45fc5bc007b7103f5a84444095d233bd44fc5bc0373bad365a8444409bee2bc544fc5bc021bd97b15784444020f0c00042fc5bc0c1864c9e578444405b9544f641fc5bc08a1f63ee5a844440d706dd1445fc5bc03d5409055b844440
  bbox:
  - -111.9418318
  - 41.0339239
  - -111.941526
  - 41.0341151
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 2.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000721 — Stewart, LeConte, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1922 1.5-story English/Tudor Revival cottage, frame pebbled stucco, asymmetrical facade, steeply pitched gablet roof, rounded-arch openings, rear shed dormer small casements, brick sills, grouped inset casements at corners, hood molding over door, brick chimney south elevation west of door; studio+garage behind (separate, merged in trace). Photo p.1 viewed (steep roof, tall chimney, arched door).

## Match decision

Nearest 18.3 m, score 21.7, 269 m2; identity_held: trace merges house (west ~10x10 m) with studio/garage east/south; model house subset only, merged remainder not filled. Chosen GERS 0c855572-e899-44e5-9017-b6df21ac0655, score 21.7, dist 18.3 m,
area 269.2 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.94170829, 41.03401961), never the NRHP
point [-111.94199636399998, 41.03406900600004]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stucco wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.6 m, total 7.2 m. Eave 3.6/total 7.2 m from Section 7 stories + photo proportions; Overture height None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

House subset only (studio/garage remainder unfilled): gablet roof, tall brick chimney seated on south elevation from ground through roof west of door, grouped corner casements, arched door + two arch windows only, rear shed dormer; deleted invented dense arched side windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 96000721 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held merged house+studio/garage trace; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/2/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Chimney floats/detaches at az90; gablet roof, grouped corner casements absent, arched windows over-dense invented
footprintProblem: merged
Fix instructions: Seat tall brick chimney on south elevation through roof, gablet, reduce openings to documented grouped casements, rear shed dormer

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Evidence: cache-ut15
nomination Text/Photos p.1 thumb (97001324 text-only, photo not digitized;
85001141 photo interior, exterior from Section 7), README evidence/fix claim,
rounds/stage-5.gltf rendered az0 (contact sheet) + az90/az180/az270 elevations,
palette from glTF materials (wall/roof/trim/accent only — second-phase
materials collapse to cream trim, capping materials where phases differ);
candidate.gltf hash-identical to rounds/stage-5.gltf. Window shards in the
painter renderer not counted; invented/blank elevations counted.

Re-judge scores: 4/3/2/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Tall chimney still detaches/floats at az90; gablet and grouped corner casements/arched door not legible
footprintProblem: merged
Regression check: Dense arched windows correctly deleted and house subset shrunk, but chimney seating regression persists.
Justification: Steep-roof stucco cottage massing/palette good; signature chimney/features fail and identity-held merged trace stays held. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
