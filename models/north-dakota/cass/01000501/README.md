---
nrhp_ref: '01000501'
name: 1916 Buffalo High School
state: north-dakota
county: Cass
city: Buffalo
address: 303 Pearl St. N
gers_id: df9871d5-21d4-4c63-abc3-80380b0e866b
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Brick/pilasters
  improved, but domed cupola still flattened into shallow hip roof and 5-bay front windows remain sparse
  X forms; side elevation blank.
lon: -97.5504222125
lat: 46.9209798125
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000501
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Brick/pilasters
    improved, but domed cupola still flattened into shallow hip roof and 5-bay front windows remain sparse
    X forms; side elevation blank.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.5504222125
  lat: 46.9209798125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e91505b0376358c0a281b3efe57547404cfa7b293c6358c0ae43da6be6754740cfd8976c3c6358c0b08394e9e17547400c9b5ce73a6358c09e18a3bfe175474011b754ef3a6358c0c2da183be175474048742a74396358c0b16f2711e17547400cb89d6c396358c0216d8896e17547406cf420f3376358c0a4c16d6de1754740e91505b0376358c0a281b3efe5754740
  bbox:
  - -97.550563
  - 46.920931
  - -97.5502739
  - 46.9210944
publishable: false
---

# 01000501 — 1916 Buffalo High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1916 Classical Revival 2-story brick school, concrete foundation, hipped asphalt/wood-shingle roof, symmetrical 5-bay front, central round-arch entry, tall rectangular sash; photo viewed (gazebo at left is not the school).

Chosen GERS `df9871d5-21d4-4c63-abc3-80380b0e866b` v1, area 332.2m2, sources ['OpenStreetMap'].
Identity: certain: named footprint, score 54.3, dist 10.7m. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.5504222125, 46.9209798125), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.5m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.1: "Domed cupola is tiny/flattened and symmetrical 5-bay round-arch front is sparse; hipped roof reads almost flat." Stage-5 fix in `sculpt.py` `refine()`: steeper hipped roof, enlarged domed cupola with louver panels, 5-bay S-front pilasters/entablature and round-arch entry surround. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
