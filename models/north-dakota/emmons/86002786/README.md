---
nrhp_ref: '86002786'
name: Saints Peter and Paul Catholic Church Complex
state: north-dakota
county: Emmons
city: Strasburg
address: First Ave.
gers_id: fa5d348f-5d34-4913-ac0d-86db1d8650c3
status: finished
held_reason: null
lon: -100.16188928947368
lat: 46.13626919473684
eave_height_m: 9.0
total_height_m: 25.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002786
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 4
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.16188928947368
  lat: 46.13626919473684
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000001e914a0c5d0a59c0dc65bfee74114740008fa8505d0a59c0cb147310741147402a0e56525d0a59c0b3902518731147404d5766005e0a59c072cfa91a7311474077d613025e0a59c01fbde13e72114740b84fd88f5e0a59c0ddfb65417211474088cb3b985e0a59c0ce2c53dd6d1147407df20b0a5e0a59c0a4ada5db6d114740ee4e2d115e0a59c05303722e6a114740c6adddd15a0a59c02f89b3226a1147405551bcca5a0a59c08033e7cf6d114740618c48145a0a59c0c2f462cd6d1147409010e50b5a0a59c03d049f30721147404f35c4c25a0a59c0fb4223337211474025b616c15a0a59c04e55eb0e73114740ad516a8a5b0a59c00d946f117311474084d2bc885b0a59c0b9d7930a7411474013d2bfc95b0a59c0f4a78dea74114740e921646a5c0a59c0a6385849751147401e914a0c5d0a59c0dc65bfee74114740
  bbox:
  - -100.1620236
  - 46.1360515
  - -100.161746
  - 46.1363918
publishable: true
---

# 86002786 — Saints Peter and Paul Catholic Church Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1909-10 brick church, rock foundation, crossing gable roof, steeple/tower 85ft, measures 128ft N-S x 50ft E-W, transept 70ft E-W, symmetrical south front, semicircular north apse, brick corbelling, arched stained-glass windows in heavy wood frames, stone foundation. Photos: south tower/front, transept gables, north apse with conical roof, tall lancet windows. Section 7 + Photos read/viewed.

Chosen GERS `fa5d348f-5d34-4913-ac0d-86db1d8650c3` v2, score 55.7, dist 5.8m,
area 604.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 55.7, name-sim 0.86 'Sts. Peter and Paul Catholic Church', 604.8m2; church only modelled, rectory/garage not modelled, complex flagged.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.16188928947368, 46.13626919473684), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.0m, total 25.9m. Nave eave 9.0m, crossing ridge c.14.5m, tower/steeple total 25.9m = 85ft (nomination); Overture height 9.559m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
