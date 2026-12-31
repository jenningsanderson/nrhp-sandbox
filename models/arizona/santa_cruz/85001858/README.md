---
nrhp_ref: '85001858'
name: House at 665 Morley Avenue
state: arizona
county: santa_cruz
city: Nogales
address: 665 Morley Ave.
gers_id: 62a2a086-43f9-4e07-b0ac-3e486eec6661
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.9344762
lat: 31.3402456
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001858.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001858.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001858
sculpt: sculpt.py
anchor:
  lon: -110.9344762
  lat: 31.3402456
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1492712ccbb5bc03034322317573f40eaae91c9cebb5bc07745950623573f4006a85fd8d0bb5bc00f03a7881d573f400e43f520cebb5bc0c7f143a511573f40f1492712ccbb5bc03034322317573f40
  bbox:
  - -110.9346219
  - 31.340113
  - -110.9343305
  - 31.3403782
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001858 — House at 665 Morley Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text inventory form + Photos PDF photo viewed. 1917-30 house at 665 Morley, 70x40ft Neo-Colonial/Period Revival tufa-stone random-coursed ashlar, hip roof asphalt shingles, boxed cornice, dormer gables with bargeboards, cast-stone window hoods/surrounds, 1/1 double-hung leaded-glass top sash, central entry, veranda infilled with aluminum storefront glazing (reversible), stone garage rear; photo shows arched side windows, dormers, storefront front.

## Match decision

Chosen GERS `62a2a086-43f9-4e07-b0ac-3e486eec6661` v1, score 90.0, dist 0.0 m,
area 385.5 m², sources OpenStreetMap. Score90.0 point-in-footprint area385.5m2 margin 68.8; larger than 70x40ft=260m2 core incl. veranda/garage zone, modelled as full block with front veranda/storefront, openings on its walls only.
Anchor = footprint ring vertex-mean (-110.93447620, 31.34024560), never the NRHP point
(-110.93457282999998, 31.34027880800005).

## Model / stages / palette / heights

1. Massing: stone block, hip roof.
2. Openings/features: arched side windows, storefront glazing front, central entry.
3. Refinement: dormers, veranda slab/awning, cast-stone hood band, chimney.
5. Fix round (stage-5): 25.6×15.2 m block rebuilt to documented 70×40 ft core (21.3×12.2 m); central storefront glazing split into two bays flanking the central door (overlap removed); veranda slab given shed roof, dormers rescaled to core. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-10.65,10.65] v[-6.1,6.1] m, u at 128.2°),
not on the full footprint bounding box. Heights eave 4.6 m / total 7.2 m:
Eave 4.6m, hip total 7.2m photo proportion (stories blank on form). Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001858 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: 25.6x15.2m block is oversize for the documented 70x40ft house and central storefront glazing overlaps the central door
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001858.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Hip roof, dormers, arched side windows, storefront front, veranda slab/columns, cast-stone band and chimney are present. Footprint includes veranda/garage zone, leaded-glass sash and bargeboards absent, and overlapping central openings are a regression. Detail check: dormers regular; storefront overlap is the detail failure.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: 385.5m2 footprint including veranda/garage zone remains oversize for the documented 70x40ft core
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Resized 21.3x12.2m core, storefront glazing split flanking the central door (overlap removed), shed veranda roof and rescaled dormers fix stage-3. Hip roof, arched side windows, cast-stone band and chimney retained regular.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
