---
nrhp_ref: '13000138'
name: Swedish Zion Lutheran Church
state: north-dakota
county: Bottineau
city: Souris
address: 32 rods from NE. corner of SE. corner T164N, R77W, sec34.
gers_id: 5eb09cc8-6d0d-4eee-b98f-6858349386f9
status: finished
held_reason: null
lon: -100.62181596
lat: 48.98617034
eave_height_m: 4.6
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000138
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.62181596
  lat: 48.98617034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004473f8ffcc2759c0faedebc0397e484063224a20ca2759c006f8c9ac397e48400a08f714ca2759c04c56a0713c7e4840ea58a5f4cc2759c0404cc2853c7e48404473f8ffcc2759c0faedebc0397e4840
  bbox:
  - -100.6218872
  - 48.9861351
  - -100.6217091
  - 48.986222
publishable: true
---

# 13000138 — Swedish Zion Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Swedish Zion Lutheran Church (1914), Souris vicinity. Section 7 read (Photos not digitized): Late Gothic Revival granite stone church, 29ft wide, length + steeple height just under 50ft, nave ~23ft sq + 12x23ft chancel, small entrance foyer appended serving as steeple foundation (west, entrance view to Turtle Mtns), buttresses, Gothic/lancet arched windows (10) + doorway, cedar shingle gable roof, concrete sills, multi-coloured rough-hewn granite walls.
Match: certain reassignment: nomination lat/lon 48-59-10.10N 100-37-17.46W converts onto this footprint 212m S of census point; size 13x9.3m vs 48x29ft church.
Chosen GERS `5eb09cc8-6d0d-4eee-b98f-6858349386f9` v4, score 0.0, 212.0m from
NRHP point, 120.6m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-100.62181596, 48.98617034), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 15.0m. Eave 4.6m/steeple 15.0m (just under 50ft per nomination).
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
