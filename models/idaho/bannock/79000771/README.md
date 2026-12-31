---
nrhp_ref: '79000771'
name: McCammon State Bank Building
state: idaho
county: bannock
city: McCammon
address: Center and 3rd Sts.
gers_id: e687c0f2-7130-415e-87df-7efa8155c4f4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.19453235
lat: 42.6537809
eave_height_m: 8.4
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000771
sculpt: sculpt.py
anchor:
  lon: -112.19453235
  lat: 42.6537809
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007fe5f7ec6f0c5cc0c0c12852ab53454084e11236720c5cc0e5a6bc0cb55345404cbca882760c5cc01c7e37ddb253454048c08d39740c5cc0f798a322a95345407fe5f7ec6f0c5cc0c0c12852ab534540
  bbox:
  - -112.1947333
  - 42.6535991
  - -112.1943314
  - 42.6539627
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000771 — McCammon State Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Two-story brick Romanesque Revival bank block, narrow round-arched entries onto inset corner porch against double-width round-arched windows adjacent bays, string courses upper facade, recessed architraves, rusticated stone foundation/sills/trim, corbelled brick cornice panels. Photo: corner chamfer entry, arched ground openings, tall round-arch upper windows, parapet cornice, side wing lower.

## Match decision

Chosen e687c0f2 v2 score90 point-in-footprint area789m2 merged bank+adjacent commercial mass. Historic bank inset 25x16m at corner end of outline; remainder demoted low side block, not 2-story full footprint. Rejected Sinclair/Short Stop named neighbors.
Anchor = footprint ring vertex-mean (-112.194532350, 42.653780900), never the NRHP point
(-112.19457204699995, 42.65383081900006). Overture 2026-12-16.0, GERS e687c0f2-7130-415e-87df-7efa8155c4f4 v2,
score 90.0, dist 0.0m, area 789.3m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 34.9x22.7 m frame u at 109.2° (see sculpt.py), roof/tower massing per nomination. Front faces -v and -u corner; inset block offset -u/-v.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.4 m / total 9.3 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.6, 0.38, 0.3, 1], roof [0.4, 0.36, 0.32, 1], accent [0.87, 0.81, 0.7, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); flat roof now roof-coloured with trim parapet cap (was brick-coloured slab); round-arched openings as seated plain stepped-arch sash, inset corner-porch diagonal wall with arch entry and s.cyl corner column, corbel panels under the cornice. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: merged — point-in 789m2 bank+adjacent commercial, bank inset 25x16m

## Judge reviews

# Independent judge — 79000771

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Flat roof is brick-coloured slab and round-arched corner entry/windows fragment into light slabs.
footprintProblem: merged — point-in 789m2 bank+adjacent commercial, bank inset 25x16m

Two-story Romanesque block, string courses and low side block present, but roof material/openings cap score.

## Independent re-judge (stage-5)

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Bank block is inset in a merged footprint with a blank lower side wing; corbelled cornice panels read weakly.
footprintProblem: too-big
