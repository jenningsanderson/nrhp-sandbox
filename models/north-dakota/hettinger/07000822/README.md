---
nrhp_ref: 07000822
name: Neuburg Congregational Church
state: north-dakota
county: Hettinger
city: Mott
address: 83rd Ave. SW and 57 St. SW
gers_id: 2aeebff1-c5fa-4648-b1e7-e6f8825dc609
status: finished
held_reason: null
lon: -102.15668077333333
lat: 46.58786462666667
eave_height_m: 4.9
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000822.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000822.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000822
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
  lon: -102.15668077333333
  lat: 46.58786462666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000def64e16088a59c0ff8a46883c4b474032f84553078a59c0d50b99863c4b4740c7b71c54078a59c076eff2be3b4b474097361c96068a59c04d7045bd3b4b474003774595068a59c0ab8ceb843c4b47408613e2db058a59c0820d3e833c4b47403f366ed6058a59c068b9c72d414b4740e5ea6c6d068a59c0fc789e2e414b4740502b966c068a59c085e6dfd3414b47400edd47c9068a59c061246a58424b474073a2b83e078a59c08ba3175a424b47409173ac9c078a59c0442564d6414b47405bd3179d078a59c0bbb72231414b4740ccb96f10088a59c0e536d032414b4740def64e16088a59c0ff8a46883c4b4740
  bbox:
  - -102.1567436
  - 46.5877606
  - -102.1566063
  - 46.5879624
publishable: true
---

# 07000822 — Neuburg Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Neuburg Congregational Church (1925), Mott vicinity. Section 7 + Photos 1-2 viewed: wood gable-roof church 30x46ft, concrete basement, south steeple/bell tower entrance vestibule, double 5-panel doors, half-circle transom, pent-gable/pediment with full eave return, bell tower 3 windows, hipped roof + 4-sided spire + wooden cross, Gothic-arched single-hung windows 4 equally spaced each side, basement windows below, 2 windows flanking steeple 2nd story, north apse/rear.
Match: certain reassignment: Overture name 'New Burke Church' = Neuburg, footprint outline includes tower+apse, nomination UTM longitude exact, 26.5m edge distance.
Chosen GERS `2aeebff1-c5fa-4648-b1e7-e6f8825dc609` v1, score 28.0, 26.5m from
NRHP point, 193.1m2, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-102.15668077333333, 46.58786462666667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.9m, total 12.5m. Eave 4.9m/spire cross 12.5m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
