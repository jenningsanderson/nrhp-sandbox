---
nrhp_ref: '87001790'
name: Oakes National Bank Block
state: north-dakota
county: Dickey
city: Oakes
address: 501 Main Ave.
gers_id: e5f22c77-e1a5-4c32-afda-21136b731fcd
status: finished
held_reason: null
lon: -98.09317333333334
lat: 46.13911251111111
eave_height_m: 8.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001790
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 4
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.09317333333334
  lat: 46.13911251111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000081e3d7b4f78558c083082758d2114740ec1dc940f98558c09445065ed21147409836774ff98558c081c52b5aca114740639c1ac3f78558c06f884c54ca1147404128942af68558c0f20a444fca114740eebc4340f48558c04b0e8e48ca11474089810937f48558c060c8ea56cf11474042a49531f48558c05f8e684cd2114740940fe61bf68558c0068b1e53d211474081e3d7b4f78558c083082758d2114740
  bbox:
  - -98.0933417
  - 46.1389857
  - -98.0930294
  - 46.1392324
publishable: true
---

# 87001790 — Oakes National Bank Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1908 two-story flat-roof bank block, reddish Menomonie brick, Kasota stone trim, series of elliptical limestone arches over fifteen second-floor and ten street-level windows/corner entry, transomed Chicago windows, Doric pilasters, modillion/dentil cornice, Craftsman parapet stone coping stepped on west, canted corner entry with marble post. Photo viewed (right background).

Chosen GERS `e5f22c77-e1a5-4c32-afda-21136b731fcd` v1, score 52.7, dist 8.9m,
area 648.3m2, sources ['OpenStreetMap']. Identity: certain: score 52.7, name-sim 0.86 National Bank Block, dist 8.9m.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-98.09317333333334, 46.13911251111111), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.8m, total 9.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Documented counts restored legibly: 15 upper + 10 street elliptical arches in dark glass, Doric pilasters with capitals on both street faces, modillion/dentil cornice, canted corner entry volume with marble post, and stepped west parapet. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
