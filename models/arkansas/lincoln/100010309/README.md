---
nrhp_ref: '100010309'
name: Cummins Prison Chapel
state: arkansas
county: lincoln
city: Grady
address: 2540 Highway 388
gers_id: 3f5baa43-bb5d-459c-a3c2-b1673f5736fa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.58486522
lat: 34.05275122
eave_height_m: 4.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010309
sculpt: sculpt.py
anchor:
  lon: -91.58486522
  lat: 34.05275122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000350000004c8281316ce556c0634d1bc4bd0641404c998a436ce556c09389004cbe0641402248ef656ce556c010913fbdbe0641404c6e14596be556c09e037058bf064140e7a507aa6be556c0621399b9c00641405128b0a56ce556c0af3a17ebc0064140696a7ea16ce556c0d20ac2cbc2064140e674594c6ce556c0964e35c4c2064140c3fa9a406ce556c0607df266c30641409376fe486ce556c09648fd50c4064140f8df4a766ce556c0a799492fc5064140d4c1b0b26ce556c05f8b27ccc5064140457af6016de556c0a609db4fc60641402dab55606de556c06bd784b4c6064140da3631c96de556c059f6c9f6c6064140625f57386ee556c0f3e8a111c7064140b6e7e8a76ee556c0d06ee305c7064140b5711f146fe556c059c8b7d2c60641408560b0766fe556c04d34a37ac6064140d3b540cc6fe556c09570d701c6064140ea53331070e556c042ba336ec5064140449c983f70e556c0664e97c5c4064140b50fc35870e556c0d1a86510c40641408ba71e6970e556c09c397f6ec3064140e42032f66fe556c07ec4af58c30641408518f90670e556c00efb986ac1064140b4c70be970e556c097b0917fc1064140c6a52a6d71e556c03e0fa441c00641406da57cad70e556c07484c256bf064140ccf2d0d270e556c0e63fa4dfbe064140aeab13e170e556c00a021a5bbe0641407f106ed770e556c09904b9d5bd0641403d21e0b570e556c0b7c13f5bbd064140d29b9b8070e556c05e34bff5bc0641405bde663b70e556c01c171fb0bc064140b5858cec6fe556c0db27918ebc0641401a4e999b6fe556c082244795bc0641403234434f6fe556c0e78d93c2bc0641406e94ab0e6fe556c04c25f213bd0641400f4757e96ee556c0d5360f71bd064140683398d06ee556c08d429259bd0641402d32f0926ee556c0b709f7cabc0641409816f5496ee556c03411363cbd0641409e04db2d6ee556c06ac8d34dbd064140623145146ee556c0b1321af9bc06414003cde7dc6de556c08e2e2581bc0641403f2d509c6de556c0a00fe03ebc064140da95f14a6de556c09adcde24bc064140e03ebcf86ce556c03ad4a535bc0641408de43cad6ce556c02ef8d96dbc0641408783296f6ce556c08e8a49c9bc064140abb8cc446ce556c0f34fba3ebd0641404c8281316ce556c0634d1bc4bd064140
  bbox:
  - -91.585048
  - 34.0526167
  - -91.584677
  - 34.0529501
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010309 — Cummins Prison Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Nomination Text+Photos PDFs not digitized (placeholder PDFs in cache). Secondary: Arkansas Heritage 2024 listing summary - designed Raymond Branton, built c.1973-1977, modern design rounded forms and central metal spire. Overture/OSM footprint itself is rounded north lobe with angular south/west wings (53-pt outline), modelled as footprint prism. Openings/materials/colors are inference, flagged; no Mapillary within 400m.

## Match decision

Chosen GERS `3f5baa43-bb5d-459c-a3c2-b1673f5736fa` v2, score 90.0, dist 0.0 m,
area 798.4 m², sources OpenStreetMap. score 90.0 point-in-footprint, area 798.4m2, margin 65.3; complex footprint is the chapel complex (3 contributing buildings), identity of footprint high, form evidence thin.
Anchor = footprint ring vertex-mean (-91.58486522, 34.05275122), never the NRHP point
(-91.58487939399998, 34.052791451000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.2×36.9 m on footprint axes (u at 0°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.
5. Judge fix (HELD 2.6, not digitized): removed invented regular tall openings, entry canopy and spire drum/finial; retained footprint prism, single entry and documented central metal spire; neutral grey palette. Awaiting separate re-judge.

Eave 4.5m inferred single tall volume; total 11.0m central spire inferred (no height in sources). Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 100010309 Cummins Prison Chapel

Scores: 3/2/3/2/3 = 2.6
Verdict: HELD
Largest discrepancy: Nomination not digitized: regular tall openings, entry canopy, drum, colours and 11 m spire height are invented around a flat-capped merged-complex prism, so the documented rounded forms/central metal spire are only generally captured.
footprintProblem: complex

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: cache Text/Photos are not-digitized placeholders; secondary summary only (rounded modern forms, central metal spire), no Mapillary. Render shows footprint prism with rounded north lobe, angular wings and central cone spire — identity/massing plausible, roof is a flat fan cap with no documented roof form. Openings are a regular invented rhythm on three sides, not evidence. Materials concrete/grey are inference. Regression/detail: spire is a spire (not statue) and signage/chimneys/dormers are correctly absent, but window regularity is over-complicated relative to evidence; stage-3 adds drum/canopy without source.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.

## Re-judge (stage-5 fix)

Final scores: 3/2/3/2/3 = 2.6
Verdict: HELD
Largest discrepancy: Nomination still not digitized: stage-5 honestly removes invented openings/canopy/drum, but blank walls, flat fan cap, neutral grey concrete and inferred 11 m spire remain unverified against the documented rounded forms/central metal spire.
footprintProblem: complex

Regression check vs stage-3: candidate.gltf = rounds/stage-5.gltf, re-rendered; regular tall openings, entry canopy and spire drum/finial removed, single entry + central cone spire (a spire, not statue) retained, no signage/chimneys/dormers invented. No new complexity; score unchanged because evidence gap, not invention, now limits openings/materials.
