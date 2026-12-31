---
nrhp_ref: '94001216'
name: Norway Lutheran Church and Cemetery
state: north-dakota
county: McHenry
city: Denbigh
address: 10 mi. S of Denbigh, S of the Souris R.
gers_id: 712f7488-833f-47cd-876a-848be6aaea7d
status: finished
held_reason: null
lon: -100.6145733111
lat: 48.1820531444
eave_height_m: 5.2
total_height_m: 19.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001216
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.6145733111
  lat: 48.1820531444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000003c12d69562759c0e525a4da4c17484039364c7e552759c026e71fd84c17484099558e7f552759c02cd8a1f54b174840583b8a73542759c06e991df34b174840f91b4872542759c068a89bd54c1748407cb8e4b8532759c03e29eed34c17484034db70b3532759c0bfb3e2c050174840f2834e63562759c066b098c75017484003c12d69562759c0e525a4da4c174840
  bbox:
  - -100.6146491
  - 48.1820053
  - -100.6144837
  - 48.1821527
publishable: true
---

# 94001216 — Norway Lutheran Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

One-story sand-brick church 1907, 36x40ft, southern 10x12ft central bell tower entrance rising 65ft; steeply pitched gable roof, dormers, tall tower with elongated metal spire, lancet openings, asphalt shingles, pent eaves, central gable dormers east/west with vergeboard and oval brick below, brick chimney west slope, five tall windows each side, two flanking tower south. Section 7 + Photos read/viewed 2026-12-30. Cemetery excluded.

Chosen GERS `712f7488-833f-47cd-876a-848be6aaea7d` v2, score 19.3, dist 103.7m,
area 176.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: held reassignment: Overture name 'Norway Lutheran Church' name-sim 0.77, 176.7m2, 16.2x12.2m vs 40x36ft+tower; NRHP point 103.7m away across cemetery/road.
Status: held pending judge. Held: reassignment: named footprint 103.7m from NRHP point (cemetery/point offset), identity assumptive.
Anchor = footprint ring vertex-mean (-100.6145733111, 48.1820531444), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 19.8m. Eave 5.2m; nave ridge 9.6m; tower spire total 19.8m (65ft nomination).
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
