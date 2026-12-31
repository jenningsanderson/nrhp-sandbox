---
nrhp_ref: '80002911'
name: Foster County Courthouse
state: north-dakota
county: Foster
city: Carrington
address: In Carrington
gers_id: 6471ed83-0aaa-4fc4-ae11-ab9a0d385970
status: finished
held_reason: null
lon: -99.12631555
lat: 47.45506404
eave_height_m: 9.2
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002911.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002911.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002911
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.12631555
  lat: 47.45506404
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000b44cd07014c858c0caed4dc23bba4740b44cd07014c858c0f957456e3cba4740508d976e12c858c023d7f26f3cba4740e54c6e6f12c858c0810706103eba474098e0d40712c858c0810706103eba4740f7ff160912c858c03807191241ba4740446cb07012c858c03807191241ba47400ecc1b7112c858c096372cb242ba47403debbf7314c858c06db87eb042ba4740074b2b7414c858c0a2f9522e43ba474054f6a79e16c858c0787aa52c43ba474089963c9e16c858c04339d1ae42ba474059ada7b118c858c019ba23ad42ba4740c4edd0b018c858c0bb89100d41ba4740a014522319c858c026ca390c41ba474041f50f2219c858c06fca260a3eba474064ce8eaf18c858c0048afd0a3eba4740d00eb8ae18c858c0a659ea6a3cba4740cb57b89b16c858c0cfd8976c3cba474000f84c9b16c858c0a06ea0c03bba4740b44cd07014c858c0caed4dc23bba4740
  bbox:
  - -99.1265343
  - 47.4549485
  - -99.1261005
  - 47.4551752
publishable: true
---

# 80002911 — Foster County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1909 brown brick, brown-brick basement, stately dome over octagonal brick tower, round windows below pediments in cardinal directions, rectangular windows intermediate faces, bull's-eye apertures in dome, crown + ball finial, front/south single columns flanked by brick pilasters, simple arched entry, metal surround central bay, original stained glass second floor front, rectangular windows keystoned arches first floor and stone lintels between pilasters second. Photos: south front pediment/portico, dome center, two main floors + basement. Courthouse only modelled.

Chosen GERS `6471ed83-0aaa-4fc4-ae11-ab9a0d385970` v1, score 90.0, dist 0.0m,
area 689.7m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint detailed courthouse outline 689.7m2; sheriff residence/jail north (separate contributing building) not modelled, flagged.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-99.12631555, 47.45506404), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.2m, total 21.5m. Eave 9.2m (basement+2 floors), dome/finial total 21.5m estimated from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): light tiered dome with cornice, crown and ball finial replacing the dark cone; round tower windows on all cardinal faces; stepped south pediment with round window, thicker portico columns with capitals and brick pilasters; basement returned to brown brick with stone water table (dark band removed). Regression check: keystoned-arch window rhythm kept. Awaiting independent re-judge.
