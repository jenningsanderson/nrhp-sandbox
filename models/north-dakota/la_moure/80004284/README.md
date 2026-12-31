---
nrhp_ref: '80004284'
name: La Moure County Courthouse
state: north-dakota
county: La Moure
city: La Moure
address: In La Moure
gers_id: 8d5e94d5-d202-420c-9195-44ca7344a316
status: finished
held_reason: null
lon: -98.291533255
lat: 46.36238236
eave_height_m: 9.6
total_height_m: 18.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004284
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.291533255
  lat: 46.36238236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000005ee3e94ba59258c046f01a4f5f2e474082469f45a59258c00a8a7a1c612e47408eaf3db3a49258c022cc4818612e4740ca54c1a8a49258c03eab71db632e4740bdeb223ba59258c02669a3df632e4740e14ed834a59258c0084ac09e652e474045251a49a79258c07fc2d9ad652e474051460147a79258c0efed4c57662e47408be2b08fa99258c0fb253d67662e47404a213592a99258c08afac9bd652e47403db25eb1ab9258c06db30ccc652e4740194fa9b7ab9258c08bd2ef0c642e4740966df13aac9258c074902111642e47405ac86d45ac9258c057b1f84d612e4740dea925c2ab9258c06ff3c649612e474084a6dbc8ab9258c0ab59677c5f2e4740c7b546a9a99258c034e14d6d5f2e47401ab4a1aca99258c00b4e33935e2e474016b88663a79258c0ff1543835e2e47408d199760a79258c029a95d5d5f2e47405ee3e94ba59258c046f01a4f5f2e4740
  bbox:
  - -98.2917646
  - 46.3622593
  - -98.2913
  - 46.3625001
publishable: true
---

# 80004284 — La Moure County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

La Moure County Courthouse (1907-09), La Moure.
Evidence read/viewed: thematic nomination description + Photos PDF pp.1-6
(1980): brown brick over concrete-finished basement, sandstone columns/window
arches; arched first-floor windows hooded with corbeled arch surround +
exaggerated keystone, second-floor windows lentiled between single pilasters;
front facade paired Corinthian columns, paired stone pilasters, two-story
entrance surround with ornate hood; tall octagonal dome tower, paired columns
at each angle, dentiled entablature, recessed pediment, keystone-arched
double-hung windows each tower wall, metal-covered dome with bull's-eye window
each vault plane, exaggerated ribbing, ball finial. Photos: front from
southeast (portico south), rear/side from northeast, pedimented end pavilions,
low hipped roof. Match: point-in-footprint 755.1m2, detailed outline.
Anchor = ring vertex-mean. Frame u east, v north; front south (-v).

Chosen GERS `8d5e94d5-d202-420c-9195-44ca7344a316` v2, score 90.0, 0.0m from
NRHP point, 755.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, detailed pavilion/portico outline.
Anchor = footprint ring vertex-mean (-98.291533255, 46.36238236), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.6m, total 18.4m. Basement + two tall floors to eave 9.6m, hip ridge 12.2m, octagonal dome tower to finial 18.4m from 1980 photos; Overture height 7.62m is a mean. Footprint 35.7x26.6m with end pavilions + centre projections.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Addressing judge's largest discrepancy (squat wide cone + missing portico
pediment): tower narrowed to radius 3.15 m with taller drum (11.0–14.9 m)
clear of the lowered/shrunk hip roof (ridge 11.5 m), bulbous ribbed dome
with dentiled entablature, inset bull's-eye discs on cardinal vault planes,
larger ball finial, paired angle columns; portico opened (solid fill
removed) with entablature + pediment proud of hip, two-story entrance with
hood and paired pilasters behind paired columns; end-pavilion pediments
raised, second-floor pilasters added. Regression check vs stage-3: window
counts/rhythm unchanged, no unevidenced complexity added. Quality
verdict/front matter unchanged — independent re-judge pending.
