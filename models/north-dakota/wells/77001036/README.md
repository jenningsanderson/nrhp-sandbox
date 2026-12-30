---
nrhp_ref: '77001036'
name: Beiseker Mansion
state: north-dakota
county: Wells
city: Fessenden
address: 2nd St. and Roberts Ave.
gers_id: f751d264-c713-4d66-8c17-af0c9fecec50
status: finished
held_reason: null
lon: -99.62206007500001
lat: 47.6489796875
eave_height_m: 7.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001036
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 4
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.62206007500001
  lat: 47.6489796875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007e3dba6ccfe758c075f9201510d3474013fd906dcfe758c02742340411d34740f6d21401cee758c0e580b80611d347401431db04cee758c0e388b5f814d34740951a9073d1e758c03d8cfff114d3474077bcc96fd1e758c0d443d90011d34740ad1adf72d0e758c0fdc2860211d34740185b0872d0e758c04b7a731310d347407e3dba6ccfe758c075f9201510d34740
  bbox:
  - -99.6221589
  - 47.6489281
  - -99.6219485
  - 47.6490775
publishable: true
---

# 77001036 — Beiseker Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Balloon-frame 2.5-story yellow residence, fieldstone foundation, clapboard floors, shingled attic, hipped primary roof with large facade/east gables and lesser rear/west gables, pair of 2-story semicircular turrets with conical roofs at facade corners, 2-story semi-hexagonal west window, triple arched facade-gable window, 1-story porch 9x115ft across facade curving around sides on posts/low stone wall, brick chimney north slope. Photo viewed.

Chosen GERS `f751d264-c713-4d66-8c17-af0c9fecec50` v1, score 26.0, dist 14.0m,
area 225.3m2, sources ['OpenStreetMap']. Identity: assumptive: nearest footprint 14m score 26, porch strip in outline; held.
Status: held pending judge. Held: assumptive nearest <=25m, held.
Anchor = footprint ring vertex-mean (-99.62206007500001, 47.6489796875), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 11.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
