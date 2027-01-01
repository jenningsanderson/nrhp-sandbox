---
nrhp_ref: 97001311
name: Deuel, Osmyn and Emily, House
state: utah
county: davis
city: Centerville
address: 271 South 200 East
gers_id: 3d552f77-baa4-40ac-8efc-269dd344c565
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87611002
lat: 40.91469772
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001311
anchor:
  lon: -111.87611002
  lat: 40.91469772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005753a3a110f85bc0b887ce7c1875444008d8fd1914f85bc08eda0e57187544403140a20914f85bc05bd3bce314754440af7b2b1213f85bc0e98da4ee1475444073bf9e0a13f85bc0c6191e56137544409c69c2f613f85bc061dee34c137544404f7056e913f85bc09e020583107544405193cfe110f85bc04b32bca310754440bcea01f310f85bc055e8723914754440f1fdc34c11f85bc06d2a41351475444098fa795311f85bc019f89b9a15754440095a379410f85bc054b428a2157544405753a3a110f85bc0b887ce7c18754440
  bbox:
  - -111.8762269
  - 40.9145664
  - -111.8760119
  - 40.9148098
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001311 — Deuel, Osmyn and Emily, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1878 west-facing two-story stone house random rubble, red brick quoins, gable roof, end chimneys removed, symmetrical facade simple cornice, stone lintels, transom+sidelights front door, 2-over-2 windows, front porch removed (metal awning + slab), c.1900 1.5-story rear wing brick enclosed north porch. Photo p.1 viewed (west facade 3 bays, awning porch).

## Match decision

Nearest 8.9 m, score 31.1, 400 m2, margin 22.9; identity_held assumptive (below 34): trace merges house+rear wing (+ Harris house candidate north is separate GERS, see 98000639); model front block + rear wing subset. Chosen GERS 3d552f77-baa4-40ac-8efc-269dd344c565, score 31.1, dist 8.9 m,
area 399.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87611002, 40.91469772), never the NRHP
point [-111.87593784199998, 40.91469060900005]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 6.0 m, total 8.4 m. Eave 6.0/total 8.4 m from Section 7 stories + photo proportions; Overture height 4.892573356628418.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Front stone block emphasised as 3-bay two-story west facade within merged trace; metal awning + slab (no full porch), brick quoins in trim contrast, transom/sidelights, lower brick rear wing with enclosed north porch distinct; cut invented side windows. End chimneys documented removed - none modelled.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001311 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held assumptive below threshold, merged trace; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: West 3-bay facade lost in long deep bar; awning/slab, brick quoins, rear wing distinction absent
footprintProblem: merged
Fix instructions: Emphasize front stone block, metal awning+slab, red-brick quoins, lower brick rear wing, cut invented side windows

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

Re-judge scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Lower rear wing is cream, not brick, and dominates az90; identity assumptive
footprintProblem: merged
Regression check: Improved (3-bay west facade, awning/slab, quoins, sparse windows); rear-wing material wrong.
Justification: Az270 west facade matches photo well (3 bays, awning, sidelights); identity-held merged trace bars passage despite near-pass geometry. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
