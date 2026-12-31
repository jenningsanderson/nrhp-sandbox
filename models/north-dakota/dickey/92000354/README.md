---
nrhp_ref: '92000354'
name: Ellendale Opera House Block
state: north-dakota
county: Dickey
city: Ellendale
address: 105--111 Main St.
gers_id: f23385be-3090-4f5a-abf3-a1b92e7680b4
status: finished
held_reason: null
lon: -98.528538125
lat: 46.001760125000004
eave_height_m: 12.8
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000354
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.528538125
  lat: 46.001760125000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004efb9c71d0a158c04adf5adc35004740cb619c64d0a158c0cf1a17693d004740e51ab0f5d6a158c058d00f7e3d0047406f18607ad6a158c03ed57cf0350047404efb9c71d0a158c04adf5adc35004740
  bbox:
  - -98.5287451
  - 46.0016437
  - -98.5283443
  - 46.0018766
publishable: true
---

# 92000354 — Ellendale Opera House Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1908 three-story Chicago-style opera block 100ft Main St x80ft x42ft high, variegated pale orange/brown/olive brick, ashlar sandstone foundation, recessed upper walls framed by piers with cast-iron Ionic capitals/bases, continuous sandstone sill course, terra-cotta bead-and-reel spandrels, corbeled moldings/flat parapet, storefronts first story, segmental west/rear windows. Photo viewed.

Chosen GERS `f23385be-3090-4f5a-abf3-a1b92e7680b4` v2, score 38.2, dist 1.8m,
area 762.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: score 38.2 dist 1.8m, footprint 31x25.8m fits 100x80ft.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-98.528538125, 46.001760125000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.8m, total 13.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Dense pier-framed Chicago windows widened/darkened on both upper floors, terra-cotta spandrel bands and continuous sill courses added, storefront glass enlarged, pier capitals added, and regular segmental side fenestration added (east side inferred, labelled as such). Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
