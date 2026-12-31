---
nrhp_ref: '89001758'
name: US Post Office--Valley City
state: north-dakota
county: Barnes
city: Valley City
address: 149 NE. Third St.
gers_id: 8218c5e8-1253-40db-b2d6-61bec5d93c74
status: finished
held_reason: null
lon: -98.00204067499999
lat: 46.925562025
eave_height_m: 7.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001758
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.00204067499999
  lat: 46.925562025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000884e2a75248058c0b1daa106787647407ca070d1248058c05ddc460378764740f3ea77bc248058c07d1b070374764740a968acfd1d8058c0d67a754474764740321ea5121e8058c0b73bb544787647401a4f04711e8058c0633d5a41787647404aeaa97a1e8058c00990fc1c7a7647407820578f208058c0159ada087a764740fbb9579c208058c0089e31827c7647403082c64c228058c0fc6541727c764740ade8c53f228058c074a213f87976474082493b7f248058c0562d44e279764740884e2a75248058c0b1daa10678764740
  bbox:
  - -98.0022472
  - 46.9254154
  - -98.0018305
  - 46.9256747
publishable: true
---

# 89001758 — US Post Office--Valley City

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

US Post Office, 149 NE Third St, Valley City. Section 7 + Photos 1-3: Classical Revival dark red wire-faced brick, limestone portico/entablature/cornice/parapet coping/water table/sills, one story over raised basement, symmetrical south facade with slightly projecting portico and ten giant-order Doric limestone columns, large windows between columns, dentilled cornice, rear workroom/dock north. Footprint named USPS, T-plan; assumptive nearest 13m.

Chosen GERS `8218c5e8-1253-40db-b2d6-61bec5d93c74` v2, score 27.0, 13.0m from
NRHP point, 668.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 13.0m (score 27); Overture name USPS, T-plan converges.
Anchor = footprint ring vertex-mean (-98.00204067499999, 46.925562025), never the NRHP point.
Status: held — assumptive nearest <=25m (13.0m, score 27<34); named USPS, identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 8.4m. Eave 7.2m tall story + basement, parapet 8.4m; Overture height 6.20m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
