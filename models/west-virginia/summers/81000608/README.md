---
nrhp_ref: '81000608'
name: Summers County Courthouse
state: west-virginia
county: summers
city: Hinton
address: Ballangee St. and 1st Ave.
gers_id: 00a17756-0fb2-4143-9127-79c103aed838
overture_version: 1
status: finished
held_reason: null
lon: -80.89125872982456
lat: 37.67226806666667
eave_height_m: 9.0
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000608
anchor:
  lon: -80.89125872982456
  lat: 37.67226806666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000003a0000001d6107840c3954c06e92d56311d64240ac32f8a00c3954c07a9cb34f11d642407cdc6dcd0c3954c050792a9611d64240764aac310d3954c003dce2d011d64240c9d23da10d3954c01bc28c8411d64240d53840d50d3954c080176cd910d642408e16b1990d3954c057b2632310d64240e78fc4260d3954c0b68c8aee0fd64240becbfbee0c3954c0fe80070610d6424006ac0b2e0c3954c07c66a4390dd64240d655815a0c3954c011f868160dd64240a6fff6860c3954c00c0d1f6c0cd64240d655815a0c3954c0e2a716b60bd642404d2d5beb0b3954c065fcfb8c0bd64240ca4e3fa80b3954c0d06a37b00bd6424030174c570b3954c072c45a7c0ad64240f443b63d0b3954c001f50b1b0ad64240ddeade2f0b3954c060cf32e609d642404eebdbee0a3954c0de0abcee08d642403cf3171f0b3954c04f22c2bf08d64240422619390b3954c05b74571b08d64240fa038afd0a3954c0fc57b15307d64240547d9d8a0a3954c07fac962a07d64240d18778350a3954c0320f4f6507d6424066193d120a3954c0e58baceb06d64240bf057ef9093954c00377459506d6424025fc9ccc093954c0df443ef905d642406c66e377093954c06357a4d304d64240d28db0a8083954c01b49827005d64240389e74c7073954c02134cc1a06d6424002188513073954c0e52f88a306d6424049db53cd073954c0a2aa532f09d642403e755199073954c00d198f5209d64240506d1569073954c0d1b8269309d642404a3a144f073954c05a2668380ad64240f04dd367073954c084013a820ad64240afa3607c073954c060e39fbe0ad64240915ca38a073954c0714e91e80ad64240d8953bd8073954c012746a1d0bd64240088d052a083954c000378b170bd64240a24e2fe7083954c0e12b15af0dd64240eacf7ea4083954c08251eee30dd64240e49c7d8a083954c0997917940ed642400d6146c2083954c0c3de1f4a0fd64240b4e73235093954c07541d8840fd64240fb09c270093954c06304f97e0fd64240786d252a0a3954c06e4a1ef411d642406c0723f6093954c0fd32182312d64240d7193ad1093954c0857247a412d64240f57700d5093954c091065cfc12d64240adf6b0170a3954c0f02202c413d64240c5c2b57f0a3954c05b913de713d642406c49a2f20a3954c085b4c6a013d642403cf3171f0b3954c0dfa3a3c112d642408fda69100b3954c0d30f8f6912d64240d0532e9e0b3954c0a301bc0512d6424030a182c30b3954c09ecebaeb11d642401d6107840c3954c06e92d56311d64240
  bbox:
  - -80.8914693
  - 37.6720223
  - -80.8910569
  - 37.6724824
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000608 — Summers County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Late Victorian red brick courthouse, rectangular mass six symmetrically placed octagonal nearly identical towers, dentiled/modillioned cornice, white full-entablature window heads, corbelled machicolation tower eaves, open-brick fretwork; orig 1875-76 48-ft square 2-story+attic hip, c.1897 corner octagonal towers slate roof, NE tower belfry extra height gabled dormers louvered belfry windows, c.1923 rear square with two towers, 1930s 32-ft flat-roof rear addition plain trim First Ave entrance; front double door scrolled segmental broken pediment, principal windows entablature pediments+transoms, round-arch + half-moon peacock grilles. Photo viewed front: two octagonal towers, hip roof, centre entrance.

## Match decision

Top score 53.7 dist 11.3 m name exact, 831.8 m2 detailed 57-vertex polygon with tower bumps, 22.7x48.6 m frame. Accepted.
Anchor = footprint ring vertex-mean (-80.89125872982456, 37.67226806666667),
never the NRHP point [-80.89112229399996, 37.672439739000026]. Footprint 831.8 m2,
dist 11.3 m, score 53.7, sources ['OpenStreetMap'],
name 'Summers County Courthouse'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.0 m, total 13.8 m. Eave 9.0/total 13.8 (belfry tower) from 2 tall stories+towers/photo; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Side-wall windows inside mid-tower cylinders suppressed (t=0.5 at v=-2 removed both sides/floors); arched tower-face windows added on outward/diagonal faces of all six octagonal towers, both floors. White entablature heads (trim) over principal front/side windows, corbelled machicolation eave rings+corbels on every tower, fretwork panel row under front cornice. NE belfry rebuilt as extra-height louvered stage (to 11.8 m, arched louver openings 3 faces) with two gabled dormers in its cone, replacing single window set into cone slope. Tower radius/extent checked: modelled width 23.2 m vs 22.7 m footprint frame; length underfill vs 48.6 m frame left as-is (frame is rotated bbox about vertex-mean anchor, not traced extent) and flagged for re-judge.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
