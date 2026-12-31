---
nrhp_ref: '76001351'
name: Bismarck Civic Auditorium
state: north-dakota
county: Burleigh
city: Bismarck
address: 201 N. 6th St.
gers_id: e52c58f7-88db-49b0-80c4-ef22df12cc5b
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Pilasters/shell-arch
  windows added on west front, but five-part facade, Ionic frieze/lettering and stepped parapet remain
  barely legible.
lon: -100.7826509
lat: 46.8066839
eave_height_m: 13.4
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001351
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Pilasters/shell-arch
    windows added on west front, but five-part facade, Ionic frieze/lettering and stepped parapet remain
    barely legible.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 2.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -100.7826509
  lat: 46.8066839
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003aa5cd821a3259c0ba69334e43674740fecbfff51b3259c08ae596564367474033839d071c3259c070e4cb553d6747409736c1dc133259c09f3a56293d67474037177fdb133259c01c42959a3d6747404a5a9654123259c04cc631923d67474056647440123259c001a02f6244674740f0e082c7123259c0549e8a65446747401dee7e70193259c054cc9c89446747401c47077f1a3259c066097c8f446747403aa5cd821a3259c0ba69334e43674740
  bbox:
  - -100.7829608
  - 46.806554
  - -100.782364
  - 46.8067798
publishable: false
---

# 76001351 — Bismarck Civic Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Auditorium 70x124ft, facade west 44ft/sides 43ft/rear fly loft 56ft, cream pressed brick facade+south, yellow brick east+north, 5-part west facade recessed entrances, shell motifs in semicircular arches over middle upper windows, sandstone pilasters, Ionic frieze AUDITORIUM lettering, modillion cornice, stepped parapet + copper shield ornament. Drawing/photo viewed.

Chosen GERS `e52c58f7-88db-49b0-80c4-ef22df12cc5b` v1, score 90.0, dist 0.0m,
area 1072.3m2, sources ['OpenStreetMap']. Identity: confident: point-in-footprint, score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-100.7826509, 46.8066839), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.4m, total 17.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): five-part west facade articulated with sandstone pilasters, shell-arch upper windows, frieze/lettering board and a stepped parapet; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
