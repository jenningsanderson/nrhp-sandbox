---
nrhp_ref: '05001203'
name: St. Joseph Catholic Church
state: kansas
county: rooks
city: Damar
address: 105 N. Oak St.
gers_id: ca369f7f-b03d-440b-9550-3a60267239ed
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; footprint oversize/merged 37.5x20.1m vs stated 135x35ft; nave
  at stated width
lon: -99.5869092
lat: 39.31836943
eave_height_m: 9.0
total_height_m: 27.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001203
sculpt: sculpt.py
anchor:
  lon: -99.5869092
  lat: 39.31836943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d655815a8ce558c0aeec2708c3a84340a9d2606493e558c01989754fc3a843408586b47c93e558c0f8dedfa0bda84340b209d5728ce558c0f882bb58bda84340d655815a8ce558c0aeec2708c3a84340
  bbox:
  - -99.5871269
  - 39.3182784
  - -99.5866915
  - 39.3184604
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; footprint oversize/merged 37.5x20.1m vs stated 135x35ft;
    nave at stated width
  sculptor_agent: 51cdd608-4c7e-4f34-97d0-eb1f9e9a299d
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001203 — St. Joseph Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; no judge scores claimed.

## Evidence

1912-17 Romanesque Revival native Lucas limestone (yellow/pink) church, 135x35 ft footprint stated, eastern facade, penny copper gabled roof (1947), symmetrical square bell towers with rounded upper portions, eight arched black louvers each, white concrete columns/belt courses/arches/watertables, eight-sided copper domed tower roofs with crosses soaring to 90 ft, centre gable with three arched doorways + stained transoms, projecting gabled centre door surround, large rose window flanked by arched stained windows, smaller rose windows in towers, arched niche with Virgin Mary statue in upper gable, five large arched stained windows each N/S, cruciform transept with rose windows, sacristies at west/back with sloped copper roofs and four rose windows. Rectory (1950s) north, not in nomination. Photos 1-3 viewed (east front).

## Match decision

Chosen ca369f7f score 31.4 dist 8.6m area 713.4m2, 37.5x20.1m E-W rectangle: length converges with stated 135ft (41m) and eastern facade; width exceeds stated 35ft (10.7m), so footprint is oversize/merged and nave modelled at stated width centred in it. Rejected f38f0e61 (score 30.7, 9.9x28.4m N-S, north of church) as the 1950s rectory explicitly excluded from nomination. Score <34, nearest-with-road assumptive: identity_held flagged.
Anchor = primary footprint ring vertex-mean (-99.58690920, 39.31836943),
never the NRHP point [-99.58689911099998, 39.31853345600007].

## Model / stages / palette / heights

1. Massing rooted in footprint axes (u=east, v=north), explicit dimensions in sculpt.py.
2. Openings/features per Section 7/photos as above.
3. Refinement: bands/cornices/columns/marquee/crosses/steps as documented; lettering not modelled.

Heights eave 9.0 m / total 27.4 m. Palette wall [0.78, 0.68, 0.48, 1],
roof [0.32, 0.48, 0.42, 1], accent [0.25, 0.28, 0.45, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used.

## Fix round (stage 5)

Tower domes rebuilt as rounded stacked rings (16-seg) instead of eight-sided cones; eight documented arched louvers per tower (was four); tall rear chimney stack added (Photo 2); Virgin Mary statue figure + head modelled in the niche instead of a plain arch window. Nave remains at stated 35 ft width centred in the oversize/merged 37.5x20.1 m footprint; identity_held/merged flag stands - width contradiction is in the footprint, not the model.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 05001203 St. Joseph Catholic Church (independent judge, did not sculpt)

Scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint is merged/oversize — 37.5x20.1 m against the stated 135x35 ft (41x10.7 m) church — so the nave/towers are centred in a rectangle nearly twice the documented width and identity remains assumptive.
footprintProblem: merged

Evidence checked: Section 7 text and Photos 1-2 in cache-ks1-4; candidate.gltf render. Wall colour is carried by texture.
Critique: Massing/roof 4 — twin square towers, cruciform transept, steep copper gable and 27.4 m (90 ft) crosses; tower domes read as eight-sided cones rather than rounded domes. Openings/bays 4 — large rose, tower roses, three arched doors, five arched stained windows per side, transept/back roses; belfry louvers 4 per tower vs eight documented. Features 3 — belt courses, door surround and niche present, but Virgin Mary statue is an arch window and the tall rear chimney stack visible in Photo 2 is missing. Materials/color 4 — yellow/pink limestone with green copper roof. Footprint fit 2 — score 31.4 assumptive match, width contradicts stated dimension; rectory rejection is sound but does not cure the merged width.
Regression/detail check: Openings regular and arched consistently; crosses (not spires/statues) correct in silhouette; dome-vs-cone and missing chimney are the detail defects.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Footprint is merged/oversize (37.5x20.1 m vs stated 41x10.7 m church) and identity assumptive, so footprint fit fails the pass bar despite strong model quality.
footprintProblem: merged

Re-judge (independent, did not sculpt/fix): stage-5 render, Section 7/photos cache-ks1-4. Domes now rounded stacked rings, eight arched louvers per tower, tall rear chimney added, Virgin Mary statue figure in niche. Twin towers/cruciform plan/copper gable/crosses, rose/stained windows, limestone palette all read. Regression/detail: openings regular/arched, crosses not spires, statue evidenced, chimney evidenced; nave at stated width centred in oversize outline.
