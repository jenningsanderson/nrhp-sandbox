---
nrhp_ref: '78001997'
name: Ray Opera House
state: north-dakota
county: Williams
city: Ray
address: 111 Main St.
gers_id: abecd2b3-ee9e-4461-a40c-0dcde95e4f9d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; False front still
  lacks legible four pedimented upper windows, plate-glass storefront and name block vs photo; rustication
  reads as horizontal slats.
lon: -103.16593879999999
lat: 48.34377135
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001997
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; False front still
    lacks legible four pedimented upper windows, plate-glass storefront and name block vs photo; rustication
    reads as horizontal slats.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -103.16593879999999
  lat: 48.34377135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015c616829cca59c0114b146b022c4840ef0b9ef8a0ca59c03acac16c022c484084cb74f9a0ca59c030421dfbfe2b4840aa85ed829cca59c006c36ff9fe2b484015c616829cca59c0114b146b022c4840
  bbox:
  - -103.1660751
  - 48.3437187
  - -103.1658025
  - 48.343824
publishable: false
---

# 78001997 — Ray Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2-story frame opera house, fieldstone foundation, curved roof concealed by stamped-metal false front simulating rusticated stone, plate-glass storefront flanking center doorway plus north stair entrance, four 1/1 upper windows with semicircular pediment head casings, classical cornice with consoles/dentils, Ray Opera House name block. Photo viewed.

Chosen GERS `abecd2b3-ee9e-4461-a40c-0dcde95e4f9d` v1, score 20.3, dist 132.2m,
area 236.4m2, sources ['OpenStreetMap']. Identity: reassigned by name-sim 0.81 'Ray Opera House Museum' 132m SE; nearer unnamed houses rejected; held.
Status: held pending judge. Held: reassigned to named Ray Opera House Museum footprint 132m from GIS point, held.
Anchor = footprint ring vertex-mean (-103.16593879999999, 48.34377135), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 9.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

False front given rustication grooves, projecting classical cornice with dentils and consoles over the four arched/pedimented upper windows, enlarged name-block panel, and plate-glass storefronts divided by piers around the centre entry. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
