---
nrhp_ref: '84003680'
name: Tucker County Courthouse and Jail
state: west-virginia
county: tucker
city: Parsons
address: 1st and Walnut Sts.
gers_id: c2ad8cdf-a264-4971-9aba-fe2fbf791377
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -79.68067268
lat: 39.09679058
eave_height_m: 10.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003680
anchor:
  lon: -79.68067268
  lat: 39.09679058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007b325aa28eeb53c0425c397b678c43400aeaa5738feb53c0acaa97df698c4340eb515d6592eb53c072e0d572678c4340f716201b92eb53c0dd0c9299668c4340557545df93eb53c0bac61d25658c434045a0fa0791eb53c0122b48d85c8c4340d535a49b8eeb53c023ec25d75e8c43404c80ab868eeb53c03543aa285e8c4340949169238deb53c088b1964c5f8c4340ecd0faa58feb53c0018750a5668c43407b325aa28eeb53c0425c397b678c4340
  bbox:
  - -79.6809004
  - 39.0965834
  - -79.6804894
  - 39.096981
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003680 — Tucker County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Tucker County Courthouse 1898-1900 red pressed brick Flemish Renaissance/Romanesque, massive rock-faced stone entrance portal flanked two towers: principal 4-story steeply pitched 4-sided roof Gothic wall dormers clock faces, subsidiary 2.5-story brick corbelled eaves conical roof hipped dormer vents, stone voussoirs/label moldings/belt courses/metal coping, curvilinear gables First/Walnut; adjacent west jail/jailor residence 1896 red brick 2-story modified rectangle hipped roof rear ell, stone entrance porch, stone cornice, hipped wall dormer, corbelled chimneys. Photo viewed SE front: clock tower, conical tower, arched portal, curvilinear gable.

## Match decision

Top score 90 point-in-footprint, 809.6 m2 combined courthouse+jail polygon, 28.1x37.2 m frame. Modelled both contributing buildings in footprint; complex flagged.
Anchor = footprint ring vertex-mean (-79.68067268, 39.09679058),
never the NRHP point [-79.68059679299995, 39.09691696800007]. Footprint 809.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.6 m, total 19.5 m. Eave 10.6/total 19.5 (clock tower) from 4-story tower/photo; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Merged footprint explicitly flagged in sculpt.py and here: single 809.6 m2 polygon covers courthouse+jail+gap/grounds; modelled sub-footprints courthouse ~15x19 m plus towers/portal and jail ~10x14.5 m plus rear ell with ~2.5 m gap, total well under polygon area - polygon NOT traced, footprint fit may honestly stay below 3 at re-judge. Pale rock-faced stone (trim) portal with voussoir/label-molding trim, clock faces front+east, Gothic clock dormers into pyramid roof on front/east faces, subsidiary-tower hipped dormer vents, and curvilinear east side gable with stepped stone coping added.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
