---
nrhp_ref: '71000228'
name: Buena Vista
state: delaware
county: new_castle
city: St. Georges
address: N of St. Georges on U.S. 13
gers_id: 20e770ee-77ba-40b1-8ed7-6164070ad11c
overture_version: 2
status: finished
lon: -75.63956352142857
lat: 39.63368714285714
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000228
anchor:
  lon: -75.63956352142857
  lat: 39.63368714285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d3fa5b02f0e852c0fa51c36d23d14340aed92505f1e852c0a85fd85020d14340aa6add61eee852c05cb45b261ed1434044e7ebe8eee852c0333be6971cd14340b6b9d683eee852c01b6fe12f1cd143409225732cefe852c070bb2b161ad14340d3fa5b02f0e852c0c9a4d0c31ad143403d073b6af1e852c0ef30372916d1434044e7ebe8eee852c0aeebbc3214d143403f5efef9ece852c0e070d52b1bd1434058a3682fece852c0f2f56ba11ad14340e1babdffeae852c04a2fc5b01ed143405c2c561eeee852c0cb91dfec20d14340690822e6ede852c00690ebf021d14340d3fa5b02f0e852c0fa51c36d23d14340
  bbox:
  - -75.6397348
  - 39.6334289
  - -75.6393432
  - 39.6338937
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000228 — Buena Vista

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate. After render
check, plinth slabs were trimmed to footprint blocks (and, for the Court
House, floating cupola-window segments removed), then all stages were
re-saved so stage-3 still equals candidate. Status held, pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Evidence

"five bay, two storey brick dwelling" "Greek Revival"; "verandah across the front features correct Doric columns"; "Double chimneys at the ends are connected by balustrades"; "service wing extends to the west from the north end"; "long wing was added to the south side" (Sec.7); front Photo p.1 viewed

## Match decision

Top candidate accepted: GERS 20e770ee-77ba-40b1-8ed7-6164070ad11c v2, score 55.0,
dist 218.6 m, area 738.7 m2, Overture name "Buena Vista",
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Buena Vista'"]. Identity confidence: confident.
NRHP point [-75.63693376463918, 39.633158951888454] is never the anchor; anchor is the footprint ring
vertex-mean (-75.63956352142857, 39.63368714285714), unverified.
Footprint problem: T-shaped merged complex (main + south long wing + NW service wing).

## Model / stages / heights

1. Massing: Five-bay main block, hip roof, SE verandah with Doric columns, roof balustrade and end chimneys; recessed two-storey south long wing; lower NW service wing.
2. Openings/features: doors/windows/bays per Section 7 and photos above.
3. Materials/refinement: palette/texture, trim bands, columns/chimneys/
   dormers/balustrades as documented in `sculpt.py`.

Eave 7.0 m, total 9.6 m (see height note in `sculpt.py`).

## Uncertainties

Block split inferred from T footprint + front photo; service-wing height/openings and rear elevations inferred; main roof read as low hip from photo.

## Stage 5 fix (2026-12-31)
Judge largest discrepancy: long south wing a dominant steep-gabled block rivalling the main house, photo shows it lower/recessed under a shallower roof; main hip too steep/tall vs low roof with balustrade deck. Fix: wing eave 6.4->5.7 m, ridge 9.0->7.3 m, front recessed to u=9.2, regular six-bay front windows with shutters per photo; main hip ridge 9.3->8.1 m with deeper inset, balustrade rails extended around front and ends between the end chimneys; service-wing roof and all chimneys lowered to match. Regression: five-bay main rhythm and wing bay rhythm preserved, footprint/GERS/anchor unchanged. Render checked vs front photo: wing now clearly subordinate, main low roof + balustrade reads. `rounds/stage-5.gltf` byte-identical to candidate.

## Judge reviews

# Judge — 71000228 (NJ8, separate critical judge, did not sculpt)

Final scores: 3.0/3.0/3.5/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Long south wing is modelled as a dominant steep-gabled block rivalling the main house, whereas photo shows it lower/recessed under a shallower roof.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps), against cached NPS nomination text/photos in cache-NC5 and a fresh render of candidate.gltf (judge-scratch-NJ8/71000228.png).

Identity confidence: confident (exact name Buena Vista, polygon overlap). Massing/roof 3.0: five-bay main block, verandah, south long wing and NW service wing present, but main hip is too steep/tall vs photo's low roof with balustrade deck, and long-wing gable dominates render. Openings/bays 3.0: main five bays regular behind verandah; long-wing front windows sparse/irregular in render, rear/service openings inferred. Features 3.5: Doric verandah columns, roof balustrade rail and end chimneys present, though double-chimney/balustrade silhouette weak. Materials/color 3.5: brick palette/texture in code matches Greek Revival brick dwelling (render lighting pale). Footprint fit 3.0: T-shaped merged complex split inferred from footprint+front photo. Below pass bar (mean<3.5).

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4.0/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: NW service-wing roof looms behind the main block in render and wing-front windows render irregularly despite regular six-bay coding.
footprintProblem: merged
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); fresh render judge-scratch-NR6/71000228.png vs cache-NC5 front photo p.1 and text. Stage-5 fix addressed the prior largest discrepancy: south long wing lowered/recessed under a shallower roof and now clearly subordinate, main hip lowered with balustrade extended between end chimneys. Massing/roof 3.5 (five-bay main, low hip, subordinate wing/service wing), openings/bays 3.5 (main five bays behind verandah, regular wing bays with shutters coded), features 4.0 (Doric verandah columns, roof balustrade, end chimneys), materials/color 3.5 (brick palette in code, render lighting pale), footprint fit 3.0 (T-shaped merged complex, block split inferred). No regression in bay rhythm; identity confident (exact name Buena Vista, polygon overlap). Meets pass bar (mean 3.5, no category <3, footprint 3).
